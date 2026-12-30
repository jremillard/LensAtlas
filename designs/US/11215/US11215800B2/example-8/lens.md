# Miniature camera lens, 5 elements, 3.84 mm, f/2.1

- lens: US11215800B2/example-8
- source: US11215800B2
- example: Example 8, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.84
- f_number: 2.1
- half_field_deg: 45.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 5
elements and 12 aspheric surfaces. The focal length is 3.84 mm at f/2.1, with a half field of 45.3
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop |
| 2 | 2.8409 | 0.691 | 1.544 / 55.86 | element 1, asphere |
| 3 | -17.2158 | 0.056 | air | asphere |
| 4 | 44.0765 | 0.225 | 1.65 / 21.54 | element 2, asphere |
| 5 | 6.8936 | 0.297 | air | asphere |
| 6 | 4.5807 | 0.331 | 1.65 / 21.54 | element 3, asphere |
| 7 | 3.5173 | 0.175 | air | asphere |
| 8 | -8.3192 | 0.8 | 1.535 / 55.66 | element 4, asphere |
| 9 | -1.5627 | 0.132 | air | asphere |
| 10 | infinity | 0.33 | 1.614 / 25.58 | asphere |
| 11 | infinity | 0.334 | air | asphere |
| 12 | 2.4548 | 0.565 | 1.535 / 55.66 | element 5, asphere |
| 13 | 1.0682 | 0.327 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.8221 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.437286 | -2.627057E-02 | -1.105853E-02 | -1.662789E-02 | 6.941113E-03 | -6.162873E-03 | 0 | 0 |
| 3 | 0 | -2.257789E-01 | 5.248531E-01 | -9.035963E-01 | 7.250968E-01 | -2.303129E-01 | 0 | 0 |
| 4 | 0 | -2.193977E-01 | 7.164887E-01 | -1.084162E+00 | 5.914885E-01 | 7.631372E-02 | -1.56358E-01 | 0 |
| 5 | -48.48042 | -1.248235E-01 | 3.896261E-01 | -6.075037E-01 | 4.099276E-01 | -1.679003E-01 | 2.660693E-02 | 0 |
| 6 | 8.714659 | -2.952848E-01 | 3.801777E-01 | -1.237578E+00 | 2.397695E+00 | -2.663415E+00 | 1.520509E+00 | -3.388557E-01 |
| 7 | 0 | -2.383081E-01 | 3.852884E-01 | -7.601375E-01 | 9.266348E-01 | -6.996166E-01 | 3.017107E-01 | -5.404776E-02 |
| 8 | 18.89818 | -1.414744E-01 | 4.83506E-01 | -6.558512E-01 | 4.613604E-01 | -1.790784E-01 | 3.828896E-02 | -3.709118E-03 |
| 9 | -1.71631 | -7.959182E-02 | 1.887608E-01 | -2.605494E-01 | 2.066037E-01 | -9.171501E-02 | 2.131199E-02 | -1.946429E-03 |
| 10 | 0 | 2.69744E-01 | -2.391135E-01 | 7.376445E-02 | 1.627236E-03 | -8.765424E-03 | 2.422761E-03 | -2.065078E-04 |
| 11 | 0 | 3.588678E-01 | -3.689691E-01 | 1.915278E-01 | -6.216931E-02 | 1.230582E-02 | -1.331186E-03 | 5.975778E-05 |
| 12 | -0.279031 | -1.8701206E-01 | 4.169125E-02 | -8.120134E-03 | 3.164097E-03 | -8.042506E-04 | 9.358626E-05 | -4.085893E-06 |
| 13 | -4.03428 | -1.054381E-01 | 4.272189E-02 | -1.477106E-02 | 3.697161E-03 | -5.654726E-04 | 4.600857E-05 | -1.514257E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.84 | mm | 0.0154 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field is the one the patent names for the invention as a whole, not next to the table.
- **Corrected misprint:** the aspheric term A16 of surface 13 is -1.514257E-06, not -1.514257E-05;
  the power of ten is wrong in the patent. Traced with TrueRay, the light spots from the middle to
  the edge of the field are now 2.8, 7, 11, 249 micrometers (rms radius); with the printed value
  they are 2.8, 7.3, 213, no light. No other single wrong digit, sign or power of ten in the table
  does as well, and the printed focal lengths don't depend on this value.
