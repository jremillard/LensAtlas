# Camera lens, 4 elements, 39 mm, f/2.88

- lens: US4983026A/embodiment-2
- source: US4983026A
- example: Table 2 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 39
- f_number: 2.88
- half_field_deg: 29
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Focal length changeable lens
system". It has 4 elements and 1 aspheric surface. The focal length is 39 mm at f/2.88, with a half
field of 29 degrees.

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
- Half field: 29 degrees.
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
| 9 | infinity | 26.531 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 5.8312E-05 | -1.8505E-06 | 9.7888E-08 | -1.3316E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 39 | mm | 0.156 | printed | Table 2 in text.md |
| bf | paraxial focus from the last surface |  | 26.531 | mm | 0.234 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- This is the master lens group alone, the short focal length of the camera. With the converter
  behind it, it is embodiment-2-converter.
- The back focal length is that of 20 °C in Table 7. It counts from the last row of this table.
- US5086355A prints the same tables.
- The table was read by an AI from the text of the patent and traced before it was taken.
