# Endoscope objective, 9 elements, 0.64034 mm, f/3.6212

- lens: US12066603B2/example-13
- source: US12066603B2
- example: Example 13, in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.64034 to 0.62321
- f_number: 3.6212 to 3.5887
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by OLYMPUS CORPORATION from the patent "Wide-angle optical system including
three lens units of -++ refractive powers, and image pickup apparatus using the same". It has 9
elements and three aspheric surfaces. The focal length is 0.64034 mm at f/3.6212. The second lens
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
- Field: image heights up to 0.644.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | object distance | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.64034 | 3.6212 | 12 | 0.305 | 0.88 |
| 2 | 0.62321 | 3.5887 | 2.3 | 0.76596 | 0.41904 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.25 | 1.883 / 40.76 | element 1 |
| 2 | 0.6145 | 0.5 | air | asphere |
| 3 | -4 | 0.3 | 1.84666 / 23.78 | element 2 |
| 4 | -3.4224 | d4 | air |  |
| 5 | 31.9001 | 0.5 | 1.883 / 40.76 | element 3, asphere |
| 6 | -17.3823 | d6 | air | asphere |
| 7 | 1.8552 | 0.33 | 1.84666 / 23.78 | element 4 |
| 8 | 46.7757 | 0.1 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 25.532 | 0.4989 | 1.7552 / 27.51 | element 5 |
| 11 | 0.8906 | 0.4 | 1.497 / 81.54 | element 6 |
| 12 | -2.4506 | 0.2 | air |  |
| 13 | 1.044 | 0.7 | 1.497 / 81.54 | element 7 |
| 14 | -1.0416 | 0.25 | 1.883 / 40.76 | element 8 |
| 15 | -6.0889 | 0.2 | air |  |
| 16 | infinity | 0.4 | 1.51633 / 64.14 | plate |
| 17 | infinity | 0.615 | air |  |
| 18 | 2.1494 | 0.4755 | 1.497 / 81.54 | element 9 |
| 19 | infinity | 0.3 | 1.51633 / 64.14 | plate |
| 20 | infinity | 0.0248 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.8313 | 1.4924E-01 | 5.1736E-02 | 1.3166E+00 | 4.5628E-01 | -1.6078E-08 |
| 5 | 0 | -1.795E-01 | 1.6874E-01 | 0 | 0 | 0 |
| 6 | 0 | -1.5197E-01 | 8.904E-02 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.64034 | mm | 0.00256 | printed | various data of the example in text.md |
| f_2 | focal length | position 2 | 0.62321 | mm | 0.00249 | printed | various data of the example in text.md |
| m_1 | magnification | position 1 | -0.050709 |  | 0.00025 | printed | various data of the example in text.md |
| m_2 | magnification | position 2 | -0.213041 |  | 0.0011 | printed | various data of the example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Real rays from object points up to 65 degrees off the axis meet within 1.6 micrometers in the far
  setting and 2.4 in the near one.
- Field: the patent prints an image height of 0.644 mm and no field angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
