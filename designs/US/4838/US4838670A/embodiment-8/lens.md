# Projection television lens, 4 lenses, F/1.04, f = 104.8 mm

- lens: US4838670A/embodiment-8
- source: US4838670A
- example: embodiment 8, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 104.8
- f_number: 1.04
- half_field_deg: 28.48
- magnification: -0.134228
- wavelength_um: 0.5461
- reading: AI

## Description

A lens for a projection television, by Konica. It throws the picture of a small, very bright picture
tube onto a large screen; a set has three of them, for red, green and blue. Glass lenses carry most
of the power, and plastic lenses with aspheric surfaces correct the picture. A liquid between the
last lens and the tube cools the tube. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is for green light (546.1 nm for the glass lens group in the middle, 543 nm for the others); the Abbe number as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 947.03 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.48 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.26 | 19.76 | 1.49425 / 55 | asphere |
| 2 | 353.891 | 22.85 | air | asphere |
| 3 | -5000 | 3.5 | 1.59201 / 31 | asphere |
| 4 | 142.545 | 10 | air | asphere |
| 5 | 94.234 | 31 | 1.59162 / 61 |  |
| 6 | -112.498 | 6 | air |  |
| 7 | 13819.94 | 6.25 | 1.49425 / 55 | asphere |
| 8 | 5450.921 | 44.5 | air | asphere |
| 9 | -55.883 | 5.5 | 1.62444 / 36.3 | cooling liquid |
| 10 | infinity | 15.99 | 1.41 | cooling liquid |
| 11 | infinity | 7 | 1.5423 | tube glass |
| 12 | infinity | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.1595 | -1.18535E-07 | -3.01683E-11 | 1.98036E-14 | -1.14E-17 |
| 2 | 42.8866 | 1.33678E-07 | -1.06863E-11 | -7.06928E-15 | -6.01613E-18 |
| 3 | 100 | -4.62708E-07 | -1.67441E-10 | 1.98711E-14 | 1.74346E-17 |
| 4 | -4.4996 | -7.37928E-08 | -1.39146E-10 | -4.02782E-14 | 2.22904E-17 |
| 7 | 0.7944 | -3.48399E-07 | -8.65361E-10 | 5.92509E-14 | 2.45463E-18 |
| 8 | 2.2086 | 1.86078E-07 | -9.81148E-10 | 2.15728E-13 | 2.99293E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 104.8 | mm | 0.419 | printed | embodiment 8 in text.md |
| magnification | magnification |  | -0.134228 |  | 0.000537 | printed | embodiment 8 in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.84 | printed | embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 10 is missing in the text. It is flat, as in the similar embodiment 9: then
  the focal length is the printed one.
- Rays at the very edge of the full aperture miss the focus by about 20 mm, unlike in the similar
  embodiment 9. One of the many asphere terms may be a misprint. They are kept as printed.
- The distance of the screen is not printed. It is calculated from the printed magnification.
- The paraxial image lies 0.65 mm behind the phosphor.
- The table was read by an AI from the text of the patent and traced before it was taken.
