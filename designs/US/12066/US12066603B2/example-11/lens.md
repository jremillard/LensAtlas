# Endoscope objective, 10 elements, 0.79078 mm, f/3.6685

- lens: US12066603B2/example-11
- source: US12066603B2
- example: Example 11, in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.79078 to 0.7817
- f_number: 3.6685 to 3.5909
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by OLYMPUS CORPORATION from the patent "Wide-angle optical system including
three lens units of -++ refractive powers, and image pickup apparatus using the same". It has 10
elements and five aspheric surfaces. The focal length is 0.79078 mm at f/3.6685. The second lens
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
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.948.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | object distance | d7 | d9 |
|---|---|---|---|---|---|
| 1 | 0.79078 | 3.6685 | 12.5 | 0.23 | 1.30502 |
| 2 | 0.7817 | 3.5909 | 2.1 | 1.06652 | 0.4685 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.25 | 1.883 / 40.76 | element 1 |
| 2 | 0.8692 | 0.588 | air | asphere |
| 3 | infinity | 0.4 | 1.494 / 75.01 | plate |
| 4 | infinity | 0.0878 | air |  |
| 5 | -9.0618 | 0.25 | 1.816 / 46.62 | element 2 |
| 6 | 1.0427 | 0.7558 | 1.80518 / 25.42 | element 3 |
| 7 | 17.0221 | d7 | air |  |
| 8 | 3.0758 | 0.4338 | 1.8061 / 40.92 | element 4, asphere |
| 9 | 3.658 | d9 | air |  |
| 10 | 2.1247 | 0.6051 | 1.72916 / 54.68 | element 5, asphere |
| 11 | 9.877 | 0.1 | air | asphere |
| 12 | infinity | 0.1 | air | stop |
| 13 | 2.463 | 0.3572 | 1.74951 / 35.33 | element 6 |
| 14 | 0.9957 | 1.5342 | 1.497 / 81.54 | element 7 |
| 15 | -4.3095 | 0.4 | air |  |
| 16 | 3.5884 | 0.3 | 1.834 / 37.16 | element 8 |
| 17 | 1.5227 | 0.5851 | 1.497 / 81.54 | element 9 |
| 18 | -405.913 | 0.6 | air | asphere |
| 19 | 3.5202 | 0.6 | 1.53172 / 48.84 | element 10 |
| 20 | infinity | 2.4 | 1.51633 / 64.14 | plate |
| 21 | infinity | 0.026 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.9776 | -8.8118E-03 | 6.8995E-02 | 0 |
| 8 | 0 | -9.1674E-04 | 3.1219E-02 | -8.505E-03 |
| 10 | 0 | -1.0574E-02 | -6.0806E-02 | 0 |
| 11 | 0 | 2.6851E-03 | -6.5815E-02 | 1.9476E-04 |
| 18 | 0 | 9.0488E-03 | -1.1887E-02 | 7.7537E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.79078 | mm | 0.00316 | printed | various data of the example in text.md |
| f_2 | focal length | position 2 | 0.7817 | mm | 0.00313 | printed | various data of the example in text.md |
| m_1 | magnification | position 1 | -0.059423 |  | 0.0003 | printed | various data of the example in text.md |
| m_2 | magnification | position 2 | -0.269569 |  | 0.0013 | printed | various data of the example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Real rays from object points up to 65 degrees off the axis meet within 4.9 micrometers in the far
  setting and 2.6 in the near one.
- Field: the patent prints an image height of 0.948 mm and no field angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
