# Projection television lens, 5 lenses, F/1, f = 90 mm

- lens: US4838670A/embodiment-3
- source: US4838670A
- example: embodiment 3, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 90.0
- f_number: 1.0
- half_field_deg: 30.1
- magnification: -0.125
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

- Object at a distance of 836.94 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.992 | 16 | 1.49425 / 55 | asphere |
| 2 | -167.517 | 17.14 | air | asphere |
| 3 | -135.098 | 3.5 | 1.62444 / 36.3 | asphere |
| 4 | 80.274 | 4.23 | air |  |
| 5 | 92.884 | 30 | 1.64275 / 60.1 |  |
| 6 | -114.641 | 1 | air |  |
| 7 | 147.04 | 15 | 1.49425 / 55 |  |
| 8 | -159.356 | 46.26 | air | asphere |
| 9 | -43.585 | 3.5 | 1.49425 / 55 | asphere |
| 10 | infinity | 13 | 1.4119 | cooling liquid |
| 11 | infinity | 11.5 | 1.5423 | tube glass |
| 12 | infinity | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.34892 | -1.02937E-06 | -3.81837E-10 | -1.37352E-13 | 0 |
| 2 | 0 | -3.92904E-07 | -5.45776E-11 | -1.07311E-13 | 0 |
| 3 | 0 | 8.07718E-08 | 2.23693E-10 | -2.53365E-14 | 0 |
| 8 | 0 | -1.59851E-08 | -1.46401E-10 | 4.9807E-14 | 0 |
| 9 | -3.74612 | -5.95154E-06 | 1.5091E-09 | -5.12277E-13 | -4.25745E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 90 | mm | 0.36 | printed | embodiment 3 in text.md |
| magnification | magnification |  | -0.125 |  | 0.0005 | printed | embodiment 3 in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.05 | printed | embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The r^4 term of surface 2 is printed as +3.92904e-7. With a minus sign, as in the similar
  embodiments 1 and 4, all rays meet within 0.8 mm; with a plus sign they miss the picture
  completely. So the minus sign is used.
- The distance of the screen is not printed. It is calculated from the printed magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
