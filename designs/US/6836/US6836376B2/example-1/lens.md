# Phone camera lens, 2 elements, 3.4 mm, f/2.8

- lens: US6836376B2/example-1
- source: US6836376B2
- example: first example, FIG. 1
- type: miniature camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.4
- f_number: 2.8
- half_field_deg: 33.75
- wavelength_um: 0.5461
- reading: AI

## Description

A very small lens of two plastic elements for the camera of a mobile phone, with the stop in front
and a cover glass over the sensor. From the patent "Imaging lens system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | -14.728 | 2 | 1.52692 / 56.2 | element 1, asphere |
| 3 | -0.936 | 0.05 | air | asphere |
| 4 | 3.417 | 0.7 | 1.58961 / 30 | element 2, asphere |
| 5 | 0.945 | 0.6 | air | asphere |
| 6 | infinity | 0.3 | 1.51825 / 64.2 | cover glass |
| 7 | infinity | 1.575 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | -6.509443E-02 | -5.683406E-02 |
| 3 | -2.823271 | -9.306843E-02 | 2.531014E-03 |
| 4 | 0 | -6.564036E-02 | 1.590278E-02 |
| 5 | -4.029063 | -2.736213E-03 | 5.491188E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4 | mm | 0.0136 | printed | line above the table |
| f_element1 | focal length of element 1 | surfaces 2 and 3 alone | 1.81 | mm | 0.00724 | printed | line above the table |
| f_element2 | focal length of element 2 | surfaces 4 and 5 alone | -2.48 | mm | 0.00992 | printed | line above the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
