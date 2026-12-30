# Miniature camera lens, 6 elements, 3.966 mm, f/2

- lens: US10551594B2/embodiment-2
- source: US10551594B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.966
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.966 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.799 | 0.345 | 1.6547 / 56.3 | element 1, asphere |
| 2 | 2.22 | 0.157 | air | asphere |
| 3 | 2.723 | 0.426 | 1.514 / 56.8 | element 2, asphere |
| 4 | 5.724 | 0.314 | air | asphere |
| 5 | 162.738 | 0.201 | 2.0936 / 20.5 | element 3, asphere |
| 6 | 162.633 | 0.28 | air | asphere |
| 7 | -2.797 | 0.497 | 2.0067 / 50.88 | element 4, asphere |
| 8 | -1.547 | 0.086 | air | asphere |
| 9 | -1.632 | 0.248 | 1.614 / 25.6 | element 5, asphere |
| 10 | -12.197 | 0.318 | air | asphere |
| 11 | 1.758 | 0.812 | 1.5082 / 30.89 | element 6, asphere |
| 12 | 2.066151 | 0.766 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.745 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.44679 | -1.7065373E-02 | 5.60866E-03 | -1.2189906E-02 | 1.2873564E-02 | -1.0146545E-02 | 2.961871E-03 | -4.74458E-04 |
| 2 | 0.20045 | -3.0851337E-02 | -2.620374E-03 | 6.167964E-03 | -3.18741E-03 | -1.409912E-02 | 8.095381E-03 | -1.3635E-03 |
| 3 | -7.3923 | 3.97757E-03 | -4.1898159E-02 | 4.093773E-03 | 3.5611499E-02 | -7.3329804E-02 | 3.2478211E-02 | -2.848081E-03 |
| 4 | 10.731 | -5.3338848E-02 | -3.4055255E-02 | -3.8093609E-02 | 5.8919045E-02 | -6.7712198E-02 | 2.7418049E-02 | -1.586218E-03 |
| 5 | -624050 | -7.6328364E-02 | -3.8476621E-02 | 0 | 0 | 0 | 0 | 0 |
| 6 | 15489 | -5.6239188E-02 | 3.6913632E-02 | -1.4130833E-01 | 1.5285362E-01 | -8.7024958E-02 | 2.1011508E-02 | -9.962E-05 |
| 7 | 3.1773 | -4.5989351E-02 | 5.7572366E-02 | 7.8546009E-02 | -5.6155537E-02 | -1.2181788E-02 | 2.0409725E-02 | -4.467725E-03 |
| 8 | -0.34359 | 1.7629915E-02 | -3.5616404E-02 | 6.0908764E-02 | -3.7151685E-02 | 1.7895711E-02 | -2.951099E-03 | -3.64591E-05 |
| 9 | -7.0199 | 2.218295E-02 | -2.0002816E-01 | 3.6188294E-01 | -4.3023355E-01 | 3.0196586E-01 | -1.1163558E-01 | 1.6767186E-02 |
| 10 | -11.801 | -1.5901181E-01 | 2.3710253E-01 | -2.5793409E-01 | 1.7127768E-01 | -6.3740415E-02 | 1.24E-02 | -9.86E-04 |
| 11 | -13.129 | -1.5901181E-01 | 3.1236768E-02 | -2.266057E-03 | -2.71613E-04 | 1.44E-05 | 7.66E-06 | -7.22E-07 |
| 12 | -6.5177 | -1.0649673E-01 | 1.6622511E-02 | -2.963044E-03 | 3.18852E-04 | -1.77E-05 | 4.01E-07 | -5.82E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.966 | mm | 0.0159 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
