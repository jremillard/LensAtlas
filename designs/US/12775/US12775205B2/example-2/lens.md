# Ultra-short projection system with three mirrors, 125x, 80 degrees

- lens: US12775205B2/example-2
- source: US12775205B2
- example: Example 2 in text.md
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
| 2 | sphere | infinity | 3.648092 | air |  |
| 3 | sphere | -250.28858 | 6 | 1.986125 / 16.48 |  |
| 4 | sphere | -49.21333 | 0.1 | air |  |
| 5 | sphere | 33.51972 | 8 | 1.92701 / 24.64 |  |
| 6 | sphere | 86.85688 | 9.357735 | air |  |
| 7 | sphere | 434.14453 | 2.126957 | 1.986125 / 16.48 |  |
| 8 | sphere | 22.97156 | 11.390743 | 1.459223 / 85.62 |  |
| 9 | sphere | -38.15519 | 27.98778 | air |  |
| 10 | sphere | 39.0007 | 7 | 1.673378 / 52.73 | aperture stop 51 |
| 11 | sphere | -113.64727 | 15.328936 | air |  |
| 12 | sphere | -54.49192 | 4.37279 | 1.930507 / 23.9 |  |
| 13 | sphere | 58.30287 | 4 | air |  |
| 14 | sphere | 79.10658 | 7 | 1.843691 / 18.54 |  |
| 15 | sphere | -52.92728 | 4.530482 | air |  |
| 16 | sphere | -27.26682 | 7.589622 | 1.986125 / 16.48 |  |
| 17 | sphere | -39.01552 | 64.695899 | air |  |
| 18 | sphere | -118.25109 | 8 | 1.9037 / 31.3 |  |
| 19 | sphere | -94.77445 | 37.635425 | air |  |
| 20 | sphere | -442.3688 | 19 | 1.804198 / 46.5 |  |
| 21 | sphere | -188.49008 | 30.169182 | air |  |
| 22 | even asphere | -65.57949 | -30.169182 | mirror | first mirror 330 |
| 23 | sphere | -188.49008 | -19 | 1.804198 / 46.5 | again through lens L10 |
| 24 | sphere | -442.3688 | -35.635425 | air |  |
| 25 | sphere | infinity | 35.635425 | mirror | second mirror 340 |
| 26 | sphere | -442.3688 | 19 | 1.804198 / 46.5 | again through lens L10 |
| 27 | sphere | -188.49008 | 51.551139 | air |  |
| 28 | even asphere | 52.78429 | -155 | mirror | third mirror 350 |
| 29 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 22 | 0.1061689 | 2.073994E-06 | -4.391544E-10 | 1.949004E-13 | -4.812829E-17 | 7.116146E-21 |
| 28 | -4.787871 | -2.904389E-08 | 1.909389E-12 | -8.308591E-17 | 2.11295E-21 | -2.328039E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | printed as Fno, see the notes; without sign | -1.429 | mm | 0.002 | printed | Example 2 in text.md |
| fM1 | focal length of the first mirror (surface 22) | alone, as in the patent R/2 | 32.79 | mm | 0.001 | printed | Example 2 in text.md |
| fM3 | focal length of the third mirror (surface 28) | alone, R/2 | -26.392 | mm | 0.001 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light goes from the small display on the left to the screen. It passes lens L10 three times,
  between the mirrors.
- All light starts above the axis: the display lies 2 to 10 mm away from the axis. Beams that start
  on the axis would be blocked by the second mirror.
- The magnification is 125: display points at 2, 4, 6, 8 and 10 mm land at 250, 500, 750, 1000 and
  1250 mm on the screen, within 0.03 percent. The point at 10 mm leaves the last mirror at about
  79.6 to 80.0 degrees; the patent prints a largest angle of 80.182 degrees.
- The patent prints "Fno 1.429". This is exactly the calculated focal length (1.4298) in all three
  examples, so the label seems to be a mistake for f. The free radius 13 of the aperture 51 gives
  about F/1.6 on the side of the display.
- The paraxial image has no meaning here, because no light runs near the axis; the picture is flat
  only for the used part.
- The aperture 51 stands at lens L05, with a radius of 13. It cuts the outer rays of the points far
  from the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
