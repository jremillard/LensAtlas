# Infrared projection lens, 4 elements, 4.5 mm, f/2.8

- lens: US10459194B2/embodiment-5
- source: US10459194B2
- example: Embodiment 5, in text.md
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
| 1 | infinity | 0.19 | air |  |
| 2 | infinity | -0.19 | air | stop |
| 3 | 1.124 | 0.612 | 1.6809 / 53.2 | asphere |
| 4 | -6.653 | 0.03 | air | asphere |
| 5 | 1.829 | 0.34 | 1.6112 / 24.0 | asphere |
| 6 | 0.872 | 0.519 | air | asphere |
| 7 | -0.766 | 0.242 | 1.6112 / 24.0 | asphere |
| 8 | 0.849 | 0.507 | air | asphere |
| 9 | -9.601 | 0.589 | 1.6112 / 24.0 | asphere |
| 10 | -0.799 | 0.5 | air | asphere |

Materials are index / Abbe number: the index near 0.94 um (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -0.73231 | -2.8178E-02 | 8.683E-02 | 1.2417E-02 | -1.1679E-01 | 0 | 0 |
| 4 | -313.67 | 4.0302E-01 | -3.4625E-02 | -1.0493E+00 | 8.4764E-01 | 0 | 0 |
| 5 | 4.8351 | 7.0662E-01 | -9.147E-02 | 9.5686E-01 | -4.9062E+00 | 8.4796E+00 | -3.5847E+00 |
| 6 | -1.7929 | 3.8759E-01 | 8.7775E-01 | 3.4398E+00 | -5.5696E+00 | 2.7203E+01 | -2.4278E+02 |
| 7 | -13.315 | -2.702E+00 | 9.8176E+00 | -1.9463E+01 | -1.2174E+03 | 1.2145E+04 | -4.2901E+04 |
| 8 | -24.165 | 7.1283E+00 | -5.8923E+01 | 6.0752E+02 | -4.4472E+03 | 1.5956E+04 | -2.3773E+04 |
| 9 | 207.44 | 4.3902E-01 | -1.2085E+00 | 6.9948E+00 | -1.5207E+01 | 1.101E+01 | 3.3157E+00 |
| 10 | 0.14062 | 7.9338E-02 | 7.8301E-01 | -3.6234E+00 | 1.6465E+01 | -3.1451E+01 | 2.8647E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.0225 | printed | Table 9 and 10 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Wavelength: the patent calls this an infrared lens for a single wavelength but does not name it.
  The table prints indices at the d line (1.694, 1.636). The printed focal lengths of the single
  elements do not fit these: over all embodiments they give 1.6809 for 1.694, 1.6112 for 1.636.
  Glass of 1.694 / 53.2 has this index near 0.94 um. The lens is written with these calculated
  indices; with them the printed focal length and image distance agree and the lens is sharper.
- In the aspheric table the rows E and F have two numbers for the four surfaces 3 to 6. They belong
  to surfaces 5 and 6: with them the lens is sharp, on surfaces 3 and 4 it is badly blurred.
- The image falls 0.06 mm before the printed distance and the focal length is 0.4 % too long. No
  single misprint was looked for.
- The table was read by an AI from the text of the patent and traced before it was taken.
