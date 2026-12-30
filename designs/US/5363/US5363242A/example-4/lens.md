# Zoom lens, 10 elements, 1 to 7.6 mm, f/1.85 to 2.65

- lens: US5363242A/example-4
- source: US5363242A
- example: Example 4 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 7.6
- f_number: 1.85 to 2.65
- half_field_deg: 27 to 3.85
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 10
elements and 2 aspheric surfaces. The focal length is 1 to 7.6 mm at f/1.85 to 2.65, with a half
field of 27 to 3.85 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 27 | 0.17 | 2.54 | 1.02 | 1.135418 |
| 2 | 7.6 | 2.65 | 3.85 | 2.52 | 0.2 | 1.02 | 1.128666 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.471 | 0.1562 | 1.80518 / 25.4 | element 1 |
| 2 | 2.939 | 0.5521 | 1.60311 / 60.7 | element 2 |
| 3 | 87.958 | 0.0417 | air |  |
| 4 | 3.069 | 0.3958 | 1.7725 / 49.6 | element 3 |
| 5 | 10.666 | d5 | air |  |
| 6 | 5.513 | 0.125 | 1.883 / 40.8 | element 4 |
| 7 | 0.838 | 0.4343 | air |  |
| 8 | -1.368 | 0.125 | 1.51742 / 52.4 | element 5 |
| 9 | 1.329 | 0.2708 | 1.84666 / 23.9 | element 6 |
| 10 | -131.124 | d10 | air |  |
| 11 | infinity | 0.2188 | air | stop |
| 12 | 2.605 | 0.5 | 1.58313 / 59.4 | element 7 |
| 13 | -14.156 | d13 | air | asphere |
| 14 | 2.831 | 0.1458 | 1.84666 / 23.9 | element 8 |
| 15 | 1.258 | 0.0131 | air |  |
| 16 | 1.311 | 0.875 | 1.58313 / 59.4 | element 9 |
| 17 | -2.359 | 0.8333 | air | asphere |
| 18 | infinity | 0.8333 | 1.51633 / 64.2 | element 10 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | 2.67E-02 | -8.672E-03 | 1.151E-02 |
| 17 | 0 | 2.614E-03 | 5.568E-03 | -2.832E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 7.6 | mm | 0.0304 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The head of the list of aspheric terms names surfaces 12 and 17. The first column is read as
  surface 13, the rear face of the same lens: on surface 12 the axis rays miss the focus by 0.8 mm
  at f = 1, on surface 13 by 0.02 mm. (With all three signs turned the terms would also work on
  surface 12, but less well.)
- The table was read by an AI from the text of the patent and traced before it was taken.
