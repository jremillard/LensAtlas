# Endoscope objective, 11 elements, 0.87488 mm, f/3.9284

- lens: US12066603B2/example-3
- source: US12066603B2
- example: Example 3, in text.md
- type: endoscope objective
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.87488 to 0.88419
- f_number: 3.9284 to 3.8945
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by OLYMPUS CORPORATION from the patent "Wide-angle optical system including
three lens units of -++ refractive powers, and image pickup apparatus using the same". It has 11
elements and two aspheric surfaces. The focal length is 0.87488 mm at f/3.9284. The second lens unit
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
| 1 | 0.87488 | 3.9284 | 17 | 0.32999 | 1.1692 |
| 2 | 0.88419 | 3.8945 | 3 | 0.94108 | 0.55811 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20 | 0.37 | 1.883 / 40.76 | element 1 |
| 2 | 1.1942 | 0.6 | air |  |
| 3 | infinity | 0.36 | 1.51633 / 64.14 | plate |
| 4 | infinity | 0.018 | air |  |
| 5 | -39.2627 | 0.2712 | 1.883 / 40.76 | element 2 |
| 6 | 2.1856 | 0.0689 | air |  |
| 7 | 1.518 | 0.3499 | 1.92286 / 18.9 | element 3 |
| 8 | 1.892 | d8 | air |  |
| 9 | 1.3113 | 0.3642 | 1.497 / 81.54 | element 4 |
| 10 | 1.5503 | d10 | air |  |
| 11 | infinity | 0.054 | air | stop |
| 12 | 2.4371 | 0.264 | 1.883 / 40.76 | element 5, asphere |
| 13 | 2.7511 | 0.0751 | air | asphere |
| 14 | 1.6332 | 0.3 | 1.883 / 40.76 | element 6 |
| 15 | 1.839 | 0.8427 | 1.51633 / 64.14 | element 7 |
| 16 | -1.2298 | 0.0861 | air |  |
| 17 | -4.6698 | 1.3113 | 1.51633 / 64.14 | element 8 |
| 18 | -1.3468 | 0.2905 | 1.84666 / 23.78 | element 9 |
| 19 | 1.9205 | 0.2998 | air |  |
| 20 | -19.8757 | 0.6269 | 1.72916 / 54.68 | element 10 |
| 21 | -2.1528 | 0.0818 | air |  |
| 22 | 3.4557 | 0.6199 | 1.883 / 40.76 | element 11 |
| 23 | -28.5947 | 0.2 | air |  |
| 24 | infinity | 1.5 | 1.51633 / 64.14 | plate |
| 25 | infinity | 0.064 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | 2.3881E-01 | 7.1261E-02 | -4.0179E-01 |
| 13 | 0 | 3.5728E-01 | 1.7739E-01 | -2.892E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.87488 | mm | 0.0035 | printed | various data of the example in text.md |
| f_2 | focal length | position 2 | 0.88419 | mm | 0.00354 | printed | various data of the example in text.md |
| m_1 | magnification | position 1 | -0.048244 |  | 0.00024 | printed | various data of the example in text.md |
| m_2 | magnification | position 2 | -0.214621 |  | 0.0011 | printed | various data of the example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Real rays from object points up to 65 degrees off the axis meet within 1.6 micrometers in the far
  setting and 5.7 in the near one.
- Field: the patent prints an image height of 1.14 mm and no field angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
