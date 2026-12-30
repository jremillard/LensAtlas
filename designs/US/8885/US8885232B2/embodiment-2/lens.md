# Document scanner lens, 6 elements, 26.317 mm, f/5.6

- lens: US8885232B2/embodiment-2
- source: US8885232B2
- example: Embodiment 2, in text.md
- type: document scanner lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 26.317
- f_number: 5.6
- half_field_deg: 30.1
- wavelength_um: 0.5461
- reading: AI

## Description

A document scanner lens by Ricoh Company, Ltd. from the patent "Scanner lens, image reader and image
forming device". It has 6 elements and two aspheric surfaces. The focal length is 26.317 mm at
f/5.6, with a half field of 30.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 282.84 from surface 1.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.072 | 2.724 | 1.6779 / 54.89 | element 1, asphere |
| 2 | 37.509 | 1.5 | 1.8503 / 32.27 | element 2 |
| 3 | 10.075 | 0.251 | air |  |
| 4 | infinity | 0.5 | air | stop |
| 5 | -21.891 | 1.5 | 1.5481 / 45.79 | element 3 |
| 6 | -142.74 | 0.1 | air |  |
| 7 | 24.063 | 3.455 | 1.6031 / 60.64 | element 4 |
| 8 | -7.249 | 0.384 | air |  |
| 9 | -6.258 | 1.5 | 1.5182 / 58.9 | element 5 |
| 10 | -18.618 | 21 | air |  |
| 11 | -19.773 | 2 | 1.5286 / 55.53 | element 6 |
| 12 | 232.728 | 0.799 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -4.26276E-05 | -4.93956E-07 | -8.99926E-08 | 4.04208E-10 |
| 12 | 0 | 9.89461E-06 | -3.55677E-07 | 9.11556E-10 | -6.0613E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26.317 | mm | 0.01 | printed | Table 3 in text.md |
| bf | paraxial image distance from the last surface of the table | object at 282.84 mm | 0.799 | mm | 0.06 | printed | Table 3 in text.md |
| m | magnification | object at 282.84 mm | -0.11102 | 1 | 0.0005 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is not printed. 282.84 mm in air follows from the printed magnification of
  0.11102.
- The contact glass (3.2 mm, n = 1.51825) on the object side and the cover glass of the sensor (0.7
  mm, n = 1.51825) are left out: the patent does not print where they stand.
- The focal length and the magnification are for the e line (546 nm). The patent also prints the
  index of each glass at that line.
- The patent prints a largest document height of 152.4 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
