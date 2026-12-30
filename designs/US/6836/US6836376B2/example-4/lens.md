# Phone camera lens, 2 elements, 3.5 mm, f/2.8

- lens: US6836376B2/example-4
- source: US6836376B2
- example: fourth example, FIG. 7
- type: miniature camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.5
- f_number: 2.8
- half_field_deg: 32.55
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
- Half field: 32.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.06 | air | stop |
| 2 | -4.873 | 1.5 | 1.52692 / 56.2 | element 1, asphere |
| 3 | -1.051 | 0.05 | air | asphere |
| 4 | 2.364 | 0.7 | 1.58961 / 30 | element 2, asphere |
| 5 | 1.05 | 0.89 | air | asphere |
| 6 | infinity | 0.3 | 1.51825 / 64.2 | cover glass |
| 7 | infinity | 1.601 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | -8.394932E-02 | -1.038451E-01 |
| 3 | -2.271394 | -7.68752E-02 | -2.17336E-02 |
| 4 | 0 | -4.642139E-02 | 1.02071E-02 |
| 5 | -3.200259 | 2.227175E-03 | 2.308215E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.5 | mm | 0.014 | printed | line above the table |
| f_element1 | focal length of element 1 | surfaces 2 and 3 alone | 2.24 | mm | 0.00896 | printed | line above the table |
| f_element2 | focal length of element 2 | surfaces 4 and 5 alone | -4 | mm | 0.016 | printed | line above the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- At the edge of the field the rays spread over 0.2 mm, much more than in the other three examples.
  The best single change is A4 of
  surface 5 ten times as large (2.227175 x 10^-2): 0.07 mm. That is not proven, so the printed value
  is kept.
- The table was read by an AI from the text of the patent and traced before it was taken.
