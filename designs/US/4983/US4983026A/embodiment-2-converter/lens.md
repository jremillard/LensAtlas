# Camera lens, 7 elements, 58.5 mm, f/4.3

- lens: US4983026A/embodiment-2-converter
- source: US4983026A
- example: Table 2 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 58.5
- f_number: 4.3
- half_field_deg: 20.25
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Focal length changeable lens
system". It has 7 elements and 1 aspheric surface. The focal length is 58.5 mm at f/4.3, with a half
field of 20.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.91 | 4.1 | 1.7725 / 49.77 | element 1 |
| 2 | 39.93 | 1 | air |  |
| 3 | -77.92 | 2.02 | 1.584 / 31 | element 2 |
| 4 | 12.05 | 2.29 | air |  |
| 5 | -29.34 | 2.23 | 1.4914 / 57.8 | element 3 |
| 6 | -15.76 | 0.33 | air |  |
| 7 | 14.57 | 2.21 | 1.4914 / 57.8 | element 4 |
| 8 | 29.1 | 2 | air | asphere |
| 9 | infinity | 1.4 | air | stop |
| 10 | 500 | 1.87 | 1.4914 / 31 | element 5 |
| 11 | -16 | 1.27 | air |  |
| 12 | -15.03 | 1.04 | 1.7883 / 47.32 | element 6 |
| 13 | 7.71 | 3 | 1.805 / 39.71 | element 7 |
| 14 | 5194.1 | 30.203 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 5.8312E-05 | -1.8505E-06 | 9.7888E-08 | -1.3316E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 58.5 | mm | 0.234 | printed | Table 2 in text.md |
| bf | paraxial focus from the last surface |  | 30.203 | mm | 0.351 | printed | Table 2 in text.md |
| ratio | power of the first converter lens divided by that of the whole converter |  | -1.9 |  | 0.006 | printed | values below Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The master lens group with the rear conversion lens group behind the stop, the long focal length
  of the camera. The master lens group alone is embodiment-2.
- The back focal length is that of 20 °C in Table 8. It counts from the last row of this table.
- Misprint corrected: radius 13 is printed as -7.71 and taken as 7.71. As printed, the focal length
  is 67.9 mm. With 7.71 it is 58.54 mm (printed 58.5), the back focal length 30.24 mm (printed
  30.203) and the ratio of the powers -1.90, as printed.
- The Abbe number of element 5 is printed as 31.0, that of the other plastic. The index 1.4914
  belongs to 57.8. It is kept as printed.
- US5086355A prints the same tables.
- The table was read by an AI from the text of the patent and traced before it was taken.
