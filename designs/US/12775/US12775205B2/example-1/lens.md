# Ultra-short projection system with three mirrors, 125x, 80 degrees

- lens: US12775205B2/example-1
- source: US12775205B2
- example: Example 1 in text.md
- type: projection lens, catadioptric
- elements: 15
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

Projection system for a projector that stands directly under the screen, 155 mm from the wall. By
SEIKO EPSON CORPORATION, from the patent "Projection system with geometric arrangement of reflective
optical systems". Lenses make a picture of the display in the air; then three mirrors spread the
light to a screen more than two meters wide. The last lens is used three times.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The light stays behind a mirror in the material it came from.

## System

- Object at a distance of 3 from surface 1.
- Stop: surface 10.
- Aperture: 26 mm diameter at the stop.
- Field: object heights up to 10.1.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25.75 | 1.51633 / 64.14 | prism 19 |
| 2 | sphere | infinity | 3.306682 | air |  |
| 3 | sphere | -528.38781 | 6 | 1.986125 / 16.48 |  |
| 4 | sphere | -53.59618 | 0.1 | air |  |
| 5 | sphere | 36.16025 | 6.593978 | 1.913041 / 28.2 |  |
| 6 | sphere | 102.64785 | 11.898469 | air |  |
| 7 | sphere | 360.09349 | 2.303687 | 1.986125 / 16.48 |  |
| 8 | sphere | 23.69596 | 10.97066 | 1.486555 / 77.12 |  |
| 9 | sphere | -43.41655 | 31.906933 | air |  |
| 10 | sphere | 39.61222 | 7 | 1.611109 / 57.56 | aperture stop 51 |
| 11 | sphere | -110.42307 | 14.196605 | air |  |
| 12 | sphere | -107.62425 | 3.384629 | 1.917513 / 26.94 |  |
| 13 | sphere | 52.74696 | 4.002725 | air |  |
| 14 | sphere | 59.79382 | 6.739074 | 1.797855 / 19.51 |  |
| 15 | sphere | -64.89773 | 4.086216 | air |  |
| 16 | sphere | -29.8544 | 6.54754 | 1.938332 / 22.41 |  |
| 17 | sphere | -50.82914 | 72.91977 | air |  |
| 18 | sphere | 275.26448 | 8 | 1.849076 / 37.72 |  |
| 19 | sphere | 1396.48188 | 38.982077 | air |  |
| 20 | sphere | -448.48764 | 19 | 1.637611 / 55.29 |  |
| 21 | sphere | -187.55816 | 25.392163 | air |  |
| 22 | even asphere | -64.43464 | -25.392163 | mirror | first mirror 330 |
| 23 | sphere | -187.55816 | -19 | 1.637611 / 55.29 | again through lens L10 |
| 24 | sphere | -448.48764 | -38.982077 | air |  |
| 25 | sphere | 1396.48188 | 38.982077 | mirror | second mirror 340 |
| 26 | sphere | -448.48764 | 19 | 1.637611 / 55.29 | again through lens L10 |
| 27 | sphere | -187.55816 | 49.210956 | air |  |
| 28 | even asphere | 53.46671 | -155 | mirror | third mirror 350 |
| 29 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 22 | 0.1051849 | 2.049492E-06 | -4.12751E-10 | 2.052322E-13 | -5.492764E-17 | 8.652296E-21 |
| 28 | -4.789571 | -2.943985E-08 | 1.922612E-12 | -8.387132E-17 | 2.160308E-21 | -2.42962E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | printed as Fno, see the notes; without sign | -1.431 | mm | 0.002 | printed | Example 1 in text.md |
| fM1 | focal length of the first mirror (surface 22) | alone, as in the patent R/2 | 32.217 | mm | 0.001 | printed | Example 1 in text.md |
| fM2 | focal length of the second mirror (surface 25) | alone, R/2 | 698.241 | mm | 0.001 | printed | Example 1 in text.md |
| fM3 | focal length of the third mirror (surface 28) | alone, R/2 | -26.733 | mm | 0.001 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light goes from the small display on the left to the screen. It passes lens L10 three times,
  between the mirrors.
- All light starts above the axis: the display lies 2 to 10 mm away from the axis. Beams that start
  on the axis would be blocked by the second mirror.
- The magnification is 125: display points at 2, 4, 6, 8 and 10 mm land at 250, 500, 750, 1000 and
  1250 mm on the screen, within 0.03 percent. The point at 10 mm leaves the last mirror at about
  79.5 to 80.1 degrees; the patent prints a largest angle of 80.143 degrees.
- The patent prints "Fno 1.431". This is exactly the calculated focal length (1.4320) in all three
  examples, so the label seems to be a mistake for f. The free radius 13 of the aperture 51 gives
  about F/1.6 on the side of the display.
- The paraxial image has no meaning here, because no light runs near the axis; the picture is flat
  only for the used part.
- The aperture 51 stands at lens L05, with a radius of 13. It cuts the outer rays of the points far
  from the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
