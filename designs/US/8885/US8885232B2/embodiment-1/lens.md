# Document scanner lens, 6 elements, 26.319 mm, f/5.6

- lens: US8885232B2/embodiment-1
- source: US8885232B2
- example: Embodiment 1, in text.md
- type: document scanner lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 26.319
- f_number: 5.6
- half_field_deg: 30.1
- wavelength_um: 0.5461
- reading: AI

## Description

A document scanner lens by Ricoh Company, Ltd. from the patent "Scanner lens, image reader and image
forming device". It has 6 elements and two aspheric surfaces. The focal length is 26.319 mm at
f/5.6, with a half field of 30.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 281.99 from surface 1.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.614 | 2.882 | 1.6779 / 54.89 | element 1, asphere |
| 2 | -21.393 | 1.5 | 1.6541 / 39.68 | element 2 |
| 3 | 10.964 | 0.248 | air |  |
| 4 | infinity | 1.5 | air | stop |
| 5 | -40 | 2.287 | 1.6541 / 39.68 | element 3 |
| 6 | -747.318 | 0.2 | air |  |
| 7 | 26.343 | 4.377 | 1.618 / 63.33 | element 4 |
| 8 | -12.121 | 4 | air |  |
| 9 | -10.099 | 1.5 | 1.6141 / 54.99 | element 5 |
| 10 | -20.341 | 14.332 | air |  |
| 11 | -15.95 | 2.173 | 1.5286 / 55.53 | element 6 |
| 12 | -200 | 1.698 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -8.71348E-05 | -2.9716E-10 | -9.69017E-08 | 1.65982E-09 |
| 12 | 0 | -6.86305E-05 | 2.14873E-07 | -6.35582E-10 | 1.04937E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26.319 | mm | 0.01 | printed | Table 1 in text.md |
| bf | paraxial image distance from the last surface of the table | object at 281.99 mm | 1.698 | mm | 0.16 | printed | Table 1 in text.md |
| m | magnification | object at 281.99 mm | -0.11102 | 1 | 0.0005 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is not printed. 281.99 mm in air follows from the printed magnification of
  0.11102.
- The contact glass (3.2 mm, n = 1.51825) on the object side and the cover glass of the sensor (0.7
  mm, n = 1.51825) are left out: the patent does not print where they stand.
- The focal length and the magnification are for the e line (546 nm). The patent also prints the
  index of each glass at that line.
- The patent prints a largest document height of 152.4 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
