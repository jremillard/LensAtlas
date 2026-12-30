# Endoscope objective, 11 elements, 0.90631 mm, f/3.9341

- lens: US12066603B2/example-2
- source: US12066603B2
- example: Example 2, in text.md
- type: endoscope objective
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.90631 to 0.91421
- f_number: 3.9341 to 3.8945
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by OLYMPUS CORPORATION from the patent "Wide-angle optical system including
three lens units of -++ refractive powers, and image pickup apparatus using the same". It has 11
elements and two aspheric surfaces. The focal length is 0.90631 mm at f/3.9341. The second lens unit
moves to focus from a far to a near object, with the outer parts at rest. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 1.14.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | object distance | d8 | d10 |
|---|---|---|---|---|---|
| 1 | 0.90631 | 3.9341 | 17 | 0.34193 | 1.1515 |
| 2 | 0.91421 | 3.8945 | 3 | 0.98043 | 0.513 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20 | 0.37 | 1.883 / 40.76 | element 1 |
| 2 | 1.2067 | 0.6 | air |  |
| 3 | infinity | 0.4 | 1.51633 / 64.14 | plate |
| 4 | infinity | 0.101 | air |  |
| 5 | -5.0015 | 0.2886 | 1.883 / 40.76 | element 2 |
| 6 | 2.9519 | 0.0923 | air |  |
| 7 | 1.855 | 0.3815 | 1.92286 / 18.9 | element 3 |
| 8 | 2.6141 | d8 | air |  |
| 9 | 1.676 | 0.5923 | 1.497 / 81.54 | element 4 |
| 10 | 2.072 | d10 | air |  |
| 11 | infinity | 0.083 | air | stop |
| 12 | 2.2198 | 0.3481 | 1.883 / 40.76 | element 5, asphere |
| 13 | 5.1027 | 0.0877 | air | asphere |
| 14 | 1.2752 | 0.3 | 1.883 / 40.76 | element 6 |
| 15 | 0.8381 | 1.2698 | 1.51633 / 64.14 | element 7 |
| 16 | -2.6992 | 0.0857 | air |  |
| 17 | -12.8077 | 0.7528 | 1.51633 / 64.14 | element 8 |
| 18 | -1.3481 | 0.2875 | 1.84666 / 23.78 | element 9 |
| 19 | 1.9079 | 0.2786 | air |  |
| 20 | 1813.5266 | 0.5922 | 1.72916 / 54.68 | element 10 |
| 21 | -2.5422 | 0.0839 | air |  |
| 22 | 3.2963 | 0.6109 | 1.883 / 40.76 | element 11 |
| 23 | -74.5199 | 0.3 | air |  |
| 24 | infinity | 1.4 | 1.51633 / 64.14 | plate |
| 25 | infinity | 0.0758 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | 9.4238E-02 | -1.3465E-01 | 6.9001E-01 | -1.1061E+00 |
| 13 | 0 | 1.294E-01 | -2.9245E-02 | 3.1386E-01 | -5.4631E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.90631 | mm | 0.00363 | printed | various data of the example in text.md |
| f_2 | focal length | position 2 | 0.91421 | mm | 0.00366 | printed | various data of the example in text.md |
| m_1 | magnification | position 1 | -0.05007 |  | 0.00025 | printed | various data of the example in text.md |
| m_2 | magnification | position 2 | -0.223755 |  | 0.0011 | printed | various data of the example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints 6.9001E-00 for A8 of surface 12. With 6.9001E-01 rays on the axis meet within 0.3
  micrometers, with the printed number they miss each other by 340. So it was corrected. The sign of
  the zero in the text also points to a lost digit.
- Real rays from object points up to 65 degrees off the axis meet within 3.3 micrometers in the far
  setting and 4.2 in the near one.
- Field: the patent prints an image height of 1.14 mm and no field angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
