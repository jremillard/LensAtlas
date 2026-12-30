# Infrared projection lens, 4 elements, 4.5 mm, f/2.8

- lens: US10459194B2/embodiment-7
- source: US10459194B2
- example: Embodiment 7, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.5
- f_number: 2.8
- half_field_deg: 6.4
- wavelength_um: 0.94
- reading: AI

## Description

An infrared projection lens by Newmax Technology from the patent "Four-piece infrared single
wavelength projection lens system". It has 4 elements with 8 aspheric surfaces. The focal length is
4.5 mm at f/2.8, with a half field of 6.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the working wavelength near 0.94 um, calculated from the printed focal
  lengths of the elements. The Abbe number is the printed one.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 700 from surface 1.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.332 | air |  |
| 2 | infinity | -0.332 | air | stop |
| 3 | 1.043 | 0.51 | 1.7863 / 40.7 | asphere |
| 4 | 1.645 | 0.03 | air | asphere |
| 5 | 1.13 | 0.426 | 1.6181 / 22.5 | asphere |
| 6 | 1.622 | 0.397 | air | asphere |
| 7 | -1.44 | 0.21 | 1.6181 / 22.5 | asphere |
| 8 | 0.594 | 0.661 | air | asphere |
| 9 | -5.063 | 0.599 | 1.6181 / 22.5 | asphere |
| 10 | -0.864 | 0.5 | air | asphere |

Materials are index / Abbe number: the index near 0.94 um (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.27729 | -1.0414E-03 | 3.201E-01 | -1.4933E+00 | 4.1256E+00 | -5.8878E+00 | 3.8611E+00 | -9.0185E-01 |
| 4 | 2.4374 | -1.3611E-01 | 5.9758E+00 | -4.1173E+01 | 1.5852E+02 | -3.6446E+02 | 4.4588E+02 | -2.2155E+02 |
| 5 | 1.1828 | -9.1367E-02 | 6.2869E+00 | -4.3354E+01 | 1.7423E+02 | -4.413E+02 | 6.0397E+02 | -3.5008E+02 |
| 6 | -16.507 | 3.7484E-01 | -2.83E+00 | 2.8304E+01 | -2.1032E+02 | 7.4854E+02 | -1.3477E+03 | 1.0012E+03 |
| 7 | -0.82237 | -2.5237E+00 | 1.143E+01 | -3.1643E+02 | 5.2875E+03 | -4.3403E+04 | 1.7398E+05 | -2.6073E+05 |
| 8 | -0.040388 | -3.3472E-02 | -2.5227E+01 | 5.6137E+02 | -3.7369E+03 | 4.8016E+03 | 3.8535E+04 | 4.8372E+04 |
| 9 | 55.397 | -3.0948E-01 | 9.6788E-01 | -1.3468E+00 | -2.0481E+01 | 8.4776E+01 | -5.9395E+01 | -3.5374E+01 |
| 10 | -0.54694 | -6.0601E-01 | 2.9079E+00 | -1.1846E+01 | 1.9638E+01 | 7.4823E+00 | -7.574E+01 | 7.7935E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.0225 | printed | Table 13 and 14 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Wavelength: the patent calls this an infrared lens for a single wavelength but does not name it.
  The table prints indices at the d line (1.806, 1.643). The printed focal lengths of the single
  elements do not fit these: over all embodiments they give 1.7863 for 1.806, 1.6181 for 1.643.
  Glass of 1.694 / 53.2 has this index near 0.94 um. The lens is written with these calculated
  indices; with them the printed focal length and image distance agree and the lens is sharper.
- The table was read by an AI from the text of the patent and traced before it was taken.
