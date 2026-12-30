# Endoscope objective, 11 elements, 0.9594 mm, f/3.9659

- lens: US12066603B2/example-1
- source: US12066603B2
- example: Example 1, in text.md
- type: endoscope objective
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.9594 to 0.97543
- f_number: 3.9659 to 3.8809
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by OLYMPUS CORPORATION from the patent "Wide-angle optical system including
three lens units of -++ refractive powers, and image pickup apparatus using the same". It has 11
elements and two aspheric surfaces. The focal length is 0.9594 mm at f/3.9659. The second lens unit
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
| 1 | 0.9594 | 3.9659 | 21 | 0.37036 | 1.30128 |
| 2 | 0.97543 | 3.8809 | 2.9 | 1.16143 | 0.51021 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.37 | 1.883 / 40.76 | element 1 |
| 2 | 1.8089 | 0.6 | air |  |
| 3 | infinity | 0.4 | 1.51633 / 64.14 | plate |
| 4 | infinity | 0.1633 | air |  |
| 5 | -7.714 | 0.2984 | 1.883 / 40.76 | element 2 |
| 6 | 3.9041 | 0.0965 | air |  |
| 7 | 2.4546 | 0.8446 | 1.92286 / 18.9 | element 3 |
| 8 | 3.1566 | d8 | air |  |
| 9 | 2.2403 | 1.5268 | 1.497 / 81.54 | element 4 |
| 10 | 3.3915 | d10 | air |  |
| 11 | infinity | 0.0783 | air | stop |
| 12 | 4.0614 | 0.3192 | 1.883 / 40.76 | element 5, asphere |
| 13 | 11.1597 | 0.083 | air | asphere |
| 14 | 2.014 | 0.3 | 1.883 / 40.76 | element 6 |
| 15 | 1.506 | 0.8356 | 1.51742 / 52.43 | element 7 |
| 16 | -1.517 | 0.0934 | air |  |
| 17 | -10.3264 | 1.2276 | 1.51633 / 64.14 | element 8 |
| 18 | -1.3625 | 0.2968 | 1.84666 / 23.78 | element 9 |
| 19 | 1.8989 | 0.2849 | air |  |
| 20 | -48.9192 | 0.5397 | 1.72916 / 54.68 | element 10 |
| 21 | -2.6727 | 0.0956 | air |  |
| 22 | 3.6698 | 0.5463 | 1.883 / 40.76 | element 11 |
| 23 | -86.8018 | 0.35 | air |  |
| 24 | infinity | 1.4 | 1.51633 / 64.14 | plate |
| 25 | infinity | 0.0757 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 12 | 0 | 2.2626E-02 | -1.5521E-01 | 7.997E-01 | -1.609E+00 | -1.8424E-01 | 1.3225E+00 |
| 13 | 0 | 5.9775E-02 | -3.6261E-02 | 2.2828E-01 | -3.7908E-01 | 7.3652E-02 | -4.9792E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.9594 | mm | 0.00384 | printed | various data of the example in text.md |
| f_2 | focal length | position 2 | 0.97543 | mm | 0.0039 | printed | various data of the example in text.md |
| m_1 | magnification | position 1 | -0.042789 |  | 0.00021 | printed | various data of the example in text.md |
| m_2 | magnification | position 2 | -0.227651 |  | 0.0011 | printed | various data of the example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Real rays from object points up to 65 degrees off the axis meet within 0.9 micrometers in the far
  setting and 2.4 in the near one.
- Field: the patent prints an image height of 1.14 mm and no field angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
