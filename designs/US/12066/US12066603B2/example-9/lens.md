# Endoscope objective, 8 elements, 0.75052 mm, f/3.7116

- lens: US12066603B2/example-9
- source: US12066603B2
- example: Example 9, in text.md
- type: endoscope objective
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.75052 to 0.72372
- f_number: 3.7116 to 3.6936
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by OLYMPUS CORPORATION from the patent "Wide-angle optical system including
three lens units of -++ refractive powers, and image pickup apparatus using the same". It has 8
elements and five aspheric surfaces. The focal length is 0.75052 mm at f/3.7116. The second lens
unit moves to focus from a far to a near object, with the outer parts at rest. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.812.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | object distance | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.75052 | 3.7116 | 16 | 0.53174 | 1.04533 |
| 2 | 0.72372 | 3.6936 | 2.5 | 1.21609 | 0.36098 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.25 | 1.883 / 40.76 | element 1 |
| 2 | 0.9272 | 1.1 | air | asphere |
| 3 | infinity | 0.4 | 1.494 / 75.01 | plate |
| 4 | infinity | d4 | air |  |
| 5 | -9.5539 | 0.6179 | 1.883 / 40.76 | element 2, asphere |
| 6 | -6.5358 | d6 | air | asphere |
| 7 | 4.3878 | 0.4161 | 1.95906 / 17.47 | element 3 |
| 8 | -3.3352 | 0.1 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | -1.5583 | 0.25 | 1.883 / 40.76 | element 4 |
| 11 | 2 | 0.54 | 1.48749 / 70.23 | element 5 |
| 12 | -1.3 | 0.1 | air |  |
| 13 | -5.7457 | 0.8 | 1.497 / 81.54 | element 6 |
| 14 | -1.2 | 0.25 | 1.84666 / 23.78 | element 7 |
| 15 | -4.2732 | 0.1 | air |  |
| 16 | 5.314 | 0.9434 | 1.497 / 81.54 | element 8, asphere |
| 17 | -1.5831 | 0.65 | air | asphere |
| 18 | infinity | 0.2 | 1.51633 / 64.14 | plate |
| 19 | infinity | 0.2 | air |  |
| 20 | infinity | 4.3 | 1.63854 / 55.38 | plate |
| 21 | infinity | 0.35 | 1.51633 / 64.14 | plate |
| 22 | infinity | 0.042 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.3786 | -4.8645E-02 | 5.8716E-02 | -7.446E-02 | 1.7666E-02 | -1.2683E-09 |
| 5 | 0 | -4.5962E-02 | 0 | 0 | 0 | 0 |
| 6 | 0 | -5.7654E-02 | 0 | 0 | 0 | 0 |
| 16 | 0 | -1.9531E-02 | 5.2759E-03 | -3.6036E-04 | 0 | 0 |
| 17 | 0 | 1.9479E-02 | 1.3298E-03 | 4.9924E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.75052 | mm | 0.003 | printed | various data of the example in text.md |
| f_2 | focal length | position 2 | 0.72372 | mm | 0.00289 | printed | various data of the example in text.md |
| m_1 | magnification | position 1 | -0.044403 |  | 0.00022 | printed | various data of the example in text.md |
| m_2 | magnification | position 2 | -0.212614 |  | 0.0011 | printed | various data of the example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Real rays from object points up to 65 degrees off the axis meet within 1.6 micrometers in the far
  setting and 4.5 in the near one.
- Field: the patent prints an image height of 0.812 mm and no field angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
