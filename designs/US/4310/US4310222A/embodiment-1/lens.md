# Retrofocus wide-angle lens, 13 elements, 14.2 mm, f/2.8

- lens: US4310222A/embodiment-1
- source: US4310222A
- example: the 1. embodiment in text.md
- type: retrofocus wide-angle lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.2
- f_number: 2.8
- half_field_deg: 57
- wavelength_um: 0.5876
- reading: AI

## Description

A retrofocus wide-angle lens by Canon Kabushiki Kaisha from the patent "Retro-focus type wide angle
lens". It has 13 elements and 1 aspheric surface. The focal length is 14.2 mm at f/2.8, with a half
field of 57 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: between surfaces 15 and 16, in the middle of the space. Its exact place is not given.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.344 | 3 | 1.6968 / 55.5 | element 1 |
| 2 | 25.494 | 10.63 | air |  |
| 3 | 56.952 | 6.14 | 1.6031 / 60.7 | element 2, asphere |
| 4 | 58.976 | 1 | air |  |
| 5 | 32.455 | 1.5 | 1.6968 / 55.5 | element 3 |
| 6 | 15.699 | 5.45 | air |  |
| 7 | 34.226 | 1.5 | 1.7725 / 49.7 | element 4 |
| 8 | 16.356 | 4.18 | air |  |
| 9 | 202.88 | 2 | 1.6968 / 55.5 | element 5 |
| 10 | 12.66 | 12.71 | 1.60342 / 38 | element 6 |
| 11 | -41.964 | 2.187 | air |  |
| 12 | 56.099 | 8.88 | 1.51742 / 52.3 | element 7 |
| 13 | -13.786 | 0.738 | air |  |
| 14 | -12.664 | 1.2 | 1.7725 / 49.7 | element 8 |
| 15 | -26.477 | 1.7 | air |  |
| 16 | 140.256 | 7.98 | 1.69895 / 30.1 | element 9 |
| 17 | -14.608 | 1 | 1.62606 / 39.1 | element 10 |
| 18 | 55.637 | 0.846 | air |  |
| 19 | -55.153 | 1 | 1.84666 / 23.9 | element 11 |
| 20 | 27.603 | 4.24 | 1.48749 / 70.1 | element 12 |
| 21 | -15.512 | 0.15 | air |  |
| 22 | 111.951 | 3.41 | 1.60311 / 60.7 | element 13 |
| 23 | -32.396 | 36.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 9.66E-06 | 2.605E-09 | -1.106E-11 | 2.26E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.2 | mm | 0.0568 | printed | the 1. embodiment in text.md |
| bf | paraxial focus from the last surface |  | 36.6 | mm | 0.0852 | printed | the 1. embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms B, C, D and E are taken as those of the powers 4, 6, 8 and 10; A is 0.
- The term D is printed as 1.106E-11, without a minus sign. Used here: -1.106E-11. With it the
  picture has 2.0 % barrel distortion at 57 degrees, as in the second and third embodiment (2.3 %);
  without it 15 % the other way. D is negative in all other embodiments.
- The text puts the diaphragm between the two halves of the rear group.
- The table was read by an AI from the text of the patent and traced before it was taken.
