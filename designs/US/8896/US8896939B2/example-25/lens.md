# Miniature camera lens, 4 elements, 0.81 mm

- lens: US8896939B2/example-25
- source: US8896939B2
- example: Example 25, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.81
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging
apparatus". It has 4 elements and 6 aspheric surfaces. The focal length is 0.81 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints KA = 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.3709 | 1.25 | 1.7725 / 49.6 | element 1 |
| 2 | 4.2759 | 2.8949 | air |  |
| 3 | -1.85 | 1.1524 | 1.53391 / 55.9 | element 2, asphere |
| 4 | 2.55 | 0.1964 | air | asphere |
| 5 | 1.5504 | 2.8232 | 1.6336 / 23.6 | element 3, asphere |
| 6 | infinity | 0.2152 | air | asphere |
| 7 | infinity | 0.205 | air | stop |
| 8 | infinity | 1.7883 | 1.53391 / 55.9 | element 4, asphere |
| 9 | -0.9023 | 1 | air | asphere |
| 10 | infinity | 0.7 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.3692 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 1.2031440E-01 | -1.4922177E-02 | -1.1057907E-03 | 1.2265390E-05 | 4.6807696E-05 | 1.5669432E-05 | 7.6886013E-07 |
| 4 | -1 | 1.4628587E-01 | 6.3017455E-03 | -5.1717128E-02 | 2.5032113E-02 | 1.5440033E-02 | 3.1938636E-03 | -1.0400210E-03 |
| 5 | -1 | 5.4749477E-02 | -4.7401933E-02 | 5.3874980E-02 | -2.2897915E-03 | -2.5881279E-03 | -4.6462627E-04 | -7.2947495E-04 |
| 6 | -1 | -1.2468997E-02 | 1.7262376E-01 | -2.3164004E-01 | 4.0612148E-02 | 1.4752492E-01 | 1.5731613E-02 | -2.1578345E-01 |
| 8 | -1 | -1.5827643E-02 | -1.1010380E-01 | -9.0987493E-01 | 4.2242195E+00 | -4.3526850E+00 | -6.8404692E+00 | -2.2707595E-01 |
| 9 | -1 | 1.0647852E-02 | -3.3848030E-02 | 1.9873223E-03 | -1.3445561E-02 | 4.7504645E-02 | 1.4767126E-02 | -2.6062200E-02 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -6.9972453E-07 | -2.7318005E-07 | -7.3804821E-08 | 2.8075729E-09 | 7.1071572E-09 | 2.2665644E-09 | 9.3651468E-10 |
| 4 | -1.3992347E-03 | -8.5474061E-04 | -3.8670595E-04 | -1.1404243E-04 | 1.1648874E-06 | 2.0993228E-05 | 2.9069908E-05 |
| 5 | -2.4590658E-04 | 4.4966266E-04 | 1.7137181E-04 | 2.6350131E-05 | -1.3710897E-05 | -1.8144646E-05 | -1.3420018E-05 |
| 6 | -3.1305341E-01 | -2.2953866E-01 | 6.4936794E-02 | 5.9013521E-01 | 1.1755377E+00 | 9.3765846E-01 | 9.9647396E-01 |
| 8 | 2.9835995E+01 | 3.4941141E+01 | -5.0752963E+01 | -1.1615801E+02 | -7.3961297E+01 | 6.6546863E+01 | 2.3185791E+02 |
| 9 | -3.2714519E-02 | -1.8690717E-02 | 3.5545372E-03 | 1.7485472E-02 | 1.7722559E-02 | 9.9312839E-03 | -8.7747712E-04 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | -1.0945731E-10 | -1.0256105E-10 | -2.4270730E-11 | 8.4487511E-12 |
| 4 | 1.8220691E-05 | 6.5870933E-06 | -1.8200537E-06 | -2.5470288E-06 |
| 5 | -1.0563392E-05 | -1.0772354E-05 | -4.7181504E-07 | 3.8781104E-06 |
| 6 | -2.5186928E+00 | -3.6970092E+00 | -6.5278757E+00 | 1.0815726E+01 |
| 8 | 6.4050224E+02 | 2.1175331E+02 | -2.4444890E+03 | 1.3756663E+03 |
| 9 | -9.2659972E-03 | -1.0445366E-02 | -6.0635409E-03 | 9.8890364E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.81 | mm | 0.006 | printed | lens table of Example 25 in text.md |
| f_element1 | focal length of element 1 in air |  | -7.66 | mm | 0.0613 | printed | lens table of Example 25 in text.md |
| f_element2 | focal length of element 2 in air |  | -1.84 | mm | 0.0147 | printed | lens table of Example 25 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
