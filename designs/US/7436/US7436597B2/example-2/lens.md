# Projection lens, 13 elements, focal length 1, f/2

- lens: US7436597B2/example-2
- source: US7436597B2
- example: Table 3 in text.md
- type: projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 44.5
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 13 elements and 4 aspheric surfaces. The focal length is 1 at f/2, with a half field of 44.5
degrees. The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 106.487 from surface 1.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.32 | 1.105 | 1.491 / 57.6 | element 1, asphere |
| 2 | -14.564 | 0.582 | air | asphere |
| 3 | 10.549 | 0.407 | 1.84666 / 23.8 | element 2 |
| 4 | 4.82 | 3.043 | air |  |
| 5 | -33.272 | 0.271 | 1.6968 / 55.5 | element 3 |
| 6 | 3.324 | 2.874 | 1.62004 / 36.3 | element 4 |
| 7 | -3.778 | 0.997 | 1.804 / 46.6 | element 5 |
| 8 | 11.27 | 14.197 | air |  |
| 9 | infinity | 2.264 | air | stop |
| 10 | 4.795 | 0.763 | 1.84666 / 23.8 | element 6 |
| 11 | 18.079 | 1.596 | air |  |
| 12 | -15.807 | 0.206 | 1.804 / 46.6 | element 7 |
| 13 | 2.958 | 1.644 | 1.497 / 81.6 | element 8 |
| 14 | -5.021 | 0.033 | air |  |
| 15 | -4.969 | 0.416 | 1.491 / 57.6 | element 9, asphere |
| 16 | -10.668 | 0.033 | air | asphere |
| 17 | 8.325 | 1.463 | 1.48749 / 70.2 | element 10 |
| 18 | -3.06 | 0.223 | 1.834 / 37.2 | element 11 |
| 19 | 6.116 | 1.343 | 1.497 / 81.6 | element 12 |
| 20 | -6.479 | 0.05 | air |  |
| 21 | 16.693 | 1.607 | 1.497 / 81.6 | element 13 |
| 22 | -4.3 | 3.912 | air |  |
| 23 | infinity | 6.184 | 1.51633 / 64.1 | glass block or cover glass |
| 24 | infinity | 0.0005892041 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.933E-03 | 1.386E-02 | -2.103E-03 | -3.605E-04 | 1.362E-04 | -8.198E-06 | -1.255E-06 | 1.207E-07 | 1.036E-08 | -1.168E-09 |
| 2 | -3.798 | -6.642E-03 | 1.276E-02 | -2.151E-03 | -4.993E-05 | 1.287E-05 | -1.173E-06 | 1.866E-06 | -9.16E-08 | -5.958E-08 | 5.852E-09 |
| 15 | 0 | 0 | 1.318E-02 | 0 | -6.41E-04 | 0 | 3.83E-05 | 0 | 6.133E-06 | 0 | 0 |
| 16 | 0 | 0 | 1.337E-02 | 0 | -4.689E-04 | 0 | 1.79E-05 | 0 | 8.532E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- The text gives half fields of 44.4 to 44.7 degrees and F-numbers of 2.00 to 2.01 for all five
  examples together; used are 44.5 degrees and 2.00.
- Surface 2, A9: the patent prints 1.866 x 10^-8, used is 1.866 x 10^-6. With the printed value the
  rays are nowhere near a focus; with the corrected one they are sharp over the whole field.
- The table was read by an AI from the text of the patent and traced before it was taken.
