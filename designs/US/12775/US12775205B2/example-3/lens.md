# Ultra-short projection system with three mirrors, 125x, 80 degrees

- lens: US12775205B2/example-3
- source: US12775205B2
- example: Example 3 in text.md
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
| 2 | sphere | infinity | 5.500921 | air |  |
| 3 | sphere | -66.02661 | 6 | 1.903658 / 31.32 |  |
| 4 | sphere | -35.31143 | 0.1 | air |  |
| 5 | sphere | 42.65748 | 8 | 1.969346 / 18.11 |  |
| 6 | sphere | -1169.06825 | 13.341182 | air |  |
| 7 | sphere | -63.9783 | 2 | 1.986125 / 16.48 |  |
| 8 | sphere | 33.87145 | 10.217155 | 1.47259 / 81.12 |  |
| 9 | sphere | -33.17772 | 18.42209 | air |  |
| 10 | sphere | 39.23909 | 7 | 1.438022 / 94.6 | aperture stop 51 |
| 11 | sphere | -117.6582 | 32.866322 | air |  |
| 12 | sphere | -28.56052 | 6.702939 | 1.88278 / 33.4 |  |
| 13 | sphere | -47.97692 | 14.14839 | air |  |
| 14 | sphere | 129.724 | 7 | 1.982136 / 16.81 |  |
| 15 | sphere | -362.02294 | 9.107801 | air |  |
| 16 | sphere | -55.17402 | 6.921911 | 1.986125 / 16.48 |  |
| 17 | sphere | -71.36157 | 67.992188 | air |  |
| 18 | sphere | 289.0418 | 8 | 1.986125 / 16.48 |  |
| 19 | even asphere | 461.29891 | 20.572641 | air |  |
| 20 | sphere | -241.32846 | 19 | 1.448364 / 89.89 |  |
| 21 | sphere | -135.63243 | 60.926881 | air |  |
| 22 | even asphere | -64.15676 | -60.926881 | mirror | first mirror 330 |
| 23 | sphere | -135.63243 | -19 | 1.448364 / 89.89 | again through lens L10 |
| 24 | sphere | -241.32846 | -20.572641 | air |  |
| 25 | even asphere | 461.29891 | 20.572641 | mirror | second mirror 340 |
| 26 | sphere | -241.32846 | 19 | 1.448364 / 89.89 | again through lens L10 |
| 27 | sphere | -135.63243 | 48.35646 | air |  |
| 28 | even asphere | 53.00842 | -155 | mirror | third mirror 350 |
| 29 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 19 | 61.66722 | -3.115222E-07 | 5.312844E-11 | -1.756324E-14 | 0 | 0 |
| 22 | 0.03383186 | 1.809685E-06 | -3.658264E-10 | 2.037076E-13 | -5.418827E-17 | 7.93418E-21 |
| 25 | 61.66722 | -3.115222E-07 | 5.312844E-11 | -1.756324E-14 | 0 | 0 |
| 28 | -4.559562 | -3.095255E-08 | 1.835285E-12 | -7.421759E-17 | 1.78666E-21 | -1.910778E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | printed as Fno, see the notes; without sign | -1.433 | mm | 0.002 | printed | Example 3 in text.md |
| fM1 | focal length of the first mirror (surface 22) | alone, as in the patent R/2 | 32.078 | mm | 0.001 | printed | Example 3 in text.md |
| fM2 | focal length of the second mirror (surface 25) | alone, R/2 | 230.649 | mm | 0.001 | printed | Example 3 in text.md |
| fM3 | focal length of the third mirror (surface 28) | alone, R/2 | -26.504 | mm | 0.001 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light goes from the small display on the left to the screen. It passes lens L10 three times,
  between the mirrors.
- All light starts above the axis: the display lies 2 to 10 mm away from the axis. Beams that start
  on the axis would be blocked by the second mirror.
- The magnification is 125: display points at 2, 4, 6, 8 and 10 mm land at 250, 500, 750, 1000 and
  1250 mm on the screen, within 0.03 percent. The point at 10 mm leaves the last mirror at about
  79.9 degrees; the patent prints a largest angle of 80.457 degrees.
- The patent prints "Fno 1.433". This is exactly the calculated focal length (1.4341) in all three
  examples, so the label seems to be a mistake for f. The free radius 13 of the aperture 51 gives
  about F/1.6 on the side of the display.
- The paraxial image has no meaning here, because no light runs near the axis; the picture is flat
  only for the used part.
- The aperture 51 stands at lens L05, with a radius of 13. It cuts the outer rays of the points far
  from the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
