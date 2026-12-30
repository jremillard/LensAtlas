# Miniature camera lens, 5 elements, 3.73 mm, f/2.03

- lens: US8885269B2/example-14
- source: US8885269B2
- example: Example 14, TABLE-US-00028 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.73
- f_number: 2.03
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
including the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is 3.73 mm
at f/2.03.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.179 behind surface 1, as printed in the patent.
- F-number 2.03 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8329 | 0.655 | 1.53391 / 55.89 | element 1, asphere |
| 2 | 6.6357 | 0.235 | air | asphere |
| 3 | 6.4580 | 0.4 | 1.63351 / 23.63 | element 2, asphere |
| 4 | 3.0715 | 0.305 | air | asphere |
| 5 | 5.8415 | 0.496 | 1.53391 / 55.89 | element 3, asphere |
| 6 | 3.1228 | 0.187 | air | asphere |
| 7 | 2.6878 | 0.762 | 1.53391 / 55.89 | element 4, asphere |
| 8 | -2.2598 | 0.288 | air | asphere |
| 9 | 2.5920 | 0.435 | 1.53391 / 55.89 | element 5, asphere |
| 10 | 0.9467 | 0.6 | air | asphere |
| 11 | infinity | 0.1 | 1.51633 / 64.14 | filter or cover glass |
| 12 | infinity | 0.398 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.497647 | -3.1084E-02 | 2.849504E-01 | -1.42385E+00 | 3.587532E+00 | -4.699816E+00 | 2.883477E+00 | -1.555445E+00 | 1.792663E+00 | 1.570704E+00 | -2.905498E+00 | -6.164376E+00 | 1.285887E+01 | -7.421121E+00 | 9.350122E-01 | 2.451284E-01 |
| 2 | 11.41475 | -2.605989E-02 | 5.160561E-02 | -2.644401E-01 | 1.473642E-01 | 1.018915E-01 | 6.140163E-01 | -1.79712E+00 | -2.08656E-01 | 3.268952E+00 | -1.83108E-01 | -4.143413E+00 | -2.135164E-01 | 6.497063E+00 | -5.291122E+00 | 1.333032E+00 |
| 3 | -44.07906 | 1.222443E-02 | -3.050532E-01 | 1.187503E+00 | -3.618509E+00 | 4.958394E+00 | -4.022545E-01 | -5.550417E+00 | -4.337483E-02 | 9.301158E+00 | -1.065225E+00 | -1.264772E+01 | 9.159063E+00 | 1.680016E-01 | -1.333336E+00 | 5.191738E-02 |
| 4 | -12.31747 | -1.833679E-02 | -8.336462E-02 | 6.728793E-01 | -2.21444E+00 | 3.159758E+00 | -6.293579E-01 | -3.905127E+00 | 5.036792E+00 | -2.722433E+00 | 1.049755E+00 | -3.14867E-01 | 8.837947E-02 | -7.459109E-01 | 8.979108E-01 | -2.94027E-01 |
| 5 | -3.67377 | -7.688574E-02 | 9.166433E-02 | -2.821178E-01 | -5.967894E-02 | 1.307977E+00 | -1.695058E+00 | 3.044455E-01 | 5.071329E-01 | 1.917801E-01 | -5.019459E-01 | 1.924233E-01 | -1.517887E-01 | 1.371428E-01 | -1.31982E-02 | -1.420855E-02 |
| 6 | -50.06128 | 2.589865E-02 | -3.974942E-01 | 7.509929E-01 | -9.907063E-01 | 6.771622E-01 | -1.696955E-01 | -8.902538E-02 | 4.739232E-01 | -6.77985E-01 | 5.891251E-01 | -3.186698E-03 | -8.700231E-02 | -6.709575E-02 | 7.095508E-02 | -1.57777E-02 |
| 7 | -32.15963 | 3.991555E-02 | -1.177844E-01 | 2.18317E-01 | -1.08076E-01 | -1.461332E-01 | 1.035059E-01 | 7.609126E-02 | -4.75369E-02 | -4.571381E-02 | 1.471373E-02 | 1.7638527E-02 | -2.436621E-03 | -3.739281E-03 | 5.225142E-04 | 1.53221E-04 |
| 8 | -5.136747 | -5.116556E-02 | 5.765151E-02 | 1.808513E-02 | 2.224663E-01 | -6.656642E-01 | 1.095462E+00 | -1.125741E+00 | 7.14572E-01 | -3.374718E-01 | 1.555436E-01 | -4.943574E-02 | -4.717152E-03 | 1.028116E-02 | -3.225343E-03 | 3.417115E-04 |
| 9 | -21.62039 | -1.937724E-02 | -4.352936E-01 | 3.067742E-01 | 2.013301E-01 | -3.25345E-01 | 7.807287E-02 | 5.898815E-02 | -2.017679E-02 | -1.179468E-02 | 6.765866E-03 | -1.143694E-03 | 7.88388E-05 | 9.458581E-05 | -5.940209E-05 | 9.192803E-06 |
| 10 | -5.541915 | 7.527775E-02 | -2.938922E-01 | 2.034613E-01 | -3.407885E-02 | 1.876451E-03 | -2.363616E-02 | 1.104883E-02 | 4.402067E-03 | -3.114234E-03 | -5.183118E-04 | 5.525324E-04 | 4.17532E-05 | -9.700765E-05 | 2.513806E-05 | -2.125558E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.73 | mm | 0.0149 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
- Unclear: off the axis the rays do not meet although the values agree with the text of the patent.
  At least two aspheric terms must be misprinted; it is not settled which. The page image is needed.
