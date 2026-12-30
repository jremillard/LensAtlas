# Projection lens for a television tube, 139.7 mm, F/1.1

- lens: US5212597A/embodiment-6
- source: US5212597A
- example: embodiment 6, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 139.7
- f_number: 1.1
- wavelength_um: 0.5461
- reading: AI

## Description

A lens for a video projector with cathode ray tubes, by Fuji. It throws the picture of a bright
one-color tube on a large screen, more than 22 times larger. Four aspheric plastic lenses do the
correcting, glass lenses with a cemented pair do the work. Two plates with cooling liquid between
them stand in front of the tube. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3346.7 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 291.09 | 9 | 1.49217 / 57.2 | asphere |
| 2 | -1365.28 | 26.75 | air | asphere |
| 3 | -103.205 | 8 | 1.49217 / 57.2 | asphere |
| 4 | -116.777 | 11.02 | air | asphere |
| 5 | infinity | 4.5 | 1.62408 / 36.3 |  |
| 6 | 121.018 | 4.14 | air |  |
| 7 | 124.755 | 23.5 | 1.59143 / 61.2 |  |
| 8 | -828.36 | 22.59 | air |  |
| 9 | 100.283 | 35 | 1.59143 / 61.2 |  |
| 10 | -165.552 | 4.75 | 1.81264 / 25.5 |  |
| 11 | -374.431 | 40.06 | air |  |
| 12 | -288.57 | 7 | 1.49217 / 57.2 | asphere |
| 13 | -177.495 | 33.27 | air | asphere |
| 14 | -60.354 | 4.9 | 1.49217 / 57.2 | asphere |
| 15 | 1676.65 | 5.4 | air | asphere |
| 16 | infinity | 6.5 | 1.54212 | glass plate |
| 17 | infinity | 4.81 | 1.43000 | cooling liquid |
| 18 | infinity | 5.75 | 1.57125 | front plate of the tube |
| 19 | infinity | 0 | air |  |

Materials are index / Abbe number; a number alone is the index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.7467192E-07 | -2.9699068E-12 | -4.0089825E-16 | -2.7906859E-19 |
| 2 | 0 | 1.5816232E-08 | 9.0793432E-12 | -5.2194187E-16 | -1.7256041E-19 |
| 3 | 0 | 7.0623531E-07 | -9.4976831E-11 | 8.7031708E-15 | -2.2250881E-19 |
| 4 | 0 | 4.6334921E-07 | -8.9595514E-11 | 8.1403418E-15 | -3.6618399E-19 |
| 12 | 0 | -7.9842886E-07 | 3.2004929E-11 | -1.6768159E-15 | -1.1752111E-20 |
| 13 | 0 | -4.0981541E-07 | -1.2683858E-11 | 3.6476696E-14 | -1.145902E-17 |
| 14 | 0 | 1.9494254E-07 | -1.7830976E-10 | 9.2302098E-14 | -1.9743393E-17 |
| 15 | 0 | 1.2820691E-08 | -4.9161488E-11 | 5.5677252E-15 | 4.8079855E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 139.7 | mm | 0.84 | printed | embodiment 6 |
| magnification | magnification, image on the tube | object at the distance above | -0.043956 |  | 0.0002 | printed | embodiment 6, printed as 22.75 towards the screen |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the distance of the screen is not printed. It is calculated from the printed
  magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Index: The text says that the refractive index is at the e line.
