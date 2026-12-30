# Miniature camera lens, 5 elements, 3.79 mm, f/2.79

- lens: US8760775B2/example-6
- source: US8760775B2
- example: Example 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.79
- f_number: 2.79
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus
including the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is 3.79 mm
at f/2.79.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 2.79 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image: surface 13, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.1938 | 0.4383 | 1.533914 / 55.89 | element 1, asphere |
| 2 | -49.9575 | 0.1 | air | asphere |
| 3 | -2.2631 | 0.3499 | 1.633506 / 23.63 | element 2, asphere |
| 4 | 33.9414 | 0.1217 | air | asphere |
| 5 | 2.8588 | 0.4173 | 1.533914 / 55.89 | element 3, asphere |
| 6 | 14.7368 | 0.6794 | air | asphere |
| 7 | 5.0375 | 0.4999 | 1.530000 / 38.81 | element 4, asphere |
| 8 | 0.9151 | 0.0999 | air | asphere |
| 9 | 1.2023 | 0.4101 | 1.533914 / 55.89 | element 5, asphere |
| 10 | 1.8905 | 0.4 | air | asphere |
| 11 | infinity | 0.1 | 1.516330 / 64.14 | filter or cover glass |
| 12 | infinity | 0.316922 | air |  |
| 13 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -15.36364 | -2.465549E-01 | 4.518494E+00 | -2.494014E+01 | 6.573909E+01 | 2.915458E+02 | -3.530001E+03 | 1.527055E+04 | -3.598722E+04 | 4.391455E+04 | -7.102739E+03 | -5.924291E+04 | 8.750159E+04 | -5.431214E+04 | 1.315129E+04 |
| 2 | -59.62706 | -1.093454E-01 | 2.880551E-01 | -1.033831E+00 | -1.154803E+00 | 7.826817E+00 | 1.535957E+01 | -1.309945E+02 | 2.596543E+02 | -1.906834E+02 | 6.983896E+01 | -2.415256E+02 | 3.679241E+02 | -1.239724E+02 | -3.676296E+01 |
| 3 | -96.65224 | 1.545711E-01 | -2.328498E+00 | 2.719506E+00 | 1.880978E+01 | -7.150975E+01 | 8.183843E+01 | 8.15726E+01 | -4.006137E+02 | 6.533282E+02 | -5.788497E+02 | 3.511107E+01 | 5.825698E+02 | -5.912281E+02 | 1.881402E+02 |
| 4 | 5.802951 | 3.794008E-02 | -6.537435E-01 | 7.821801E-02 | 9.060856E+00 | -3.092614E+01 | 6.593876E+01 | -8.843603E+01 | 5.487128E+01 | -1.321666E+01 | 1.094969E+02 | -3.299196E+02 | 4.249637E+02 | -2.708199E+02 | 6.939563E+01 |
| 5 | -101 | -7.600864E-02 | 4.203055E-01 | -3.995954E+00 | 1.097751E+01 | -1.078898E+01 | -8.222623E+00 | 3.255882E+01 | -1.71341E+01 | -2.627058E+01 | -1.352425E+01 | 1.177546E+02 | -1.066045E+02 | 1.347545E+01 | 1.151753E+01 |
| 6 | -3.121456 | 8.791795E-03 | -4.2937E-01 | 3.422301E-01 | -2.265731E+00 | 9.217024E+00 | -1.323308E+01 | -2.018529E+00 | 2.750405E+01 | -3.127615E+01 | 1.481214E+01 | 9.576361E-01 | -1.630911E+01 | 2.04227E+01 | -7.762393E+00 |
| 7 | -100.5514 | -1.643057E-01 | 2.190063E-01 | -2.191644E+00 | 3.070719E+00 | 1.899029E+00 | -5.201129E+00 | -1.280504E+01 | 3.050111E+01 | -7.591167E+00 | -2.818602E+01 | 2.937473E+01 | -1.42341E+01 | 6.500149E+00 | -1.988468E+00 |
| 8 | -12.17999 | -3.621806E-01 | 1.848603E-01 | -4.52541E-01 | 9.170343E-02 | 4.924981E-01 | -7.364388E-01 | 9.618025E-01 | -1.106511E+00 | 6.411211E-01 | 4.072528E-03 | -1.258509E-01 | 4.182543E-03 | 2.007294E-02 | -3.857535E-03 |
| 9 | -35.41627 | 7.358342E-03 | -1.031968E+00 | -3.615432E-02 | 1.745557E+00 | -7.181677E-01 | -6.381234E-01 | 2.733186E-01 | 1.674303E-01 | -2.187469E-02 | -4.898634E-02 | -1.962145E-02 | 3.350212E-02 | -1.165323E-02 | 1.344595E-03 |
| 10 | -4.35129 | -8.389041E-02 | -9.220507E-01 | 1.053574E+00 | 2.592836E-01 | -8.21188E-01 | 2.366505E-01 | 8.865888E-02 | 1.029488E-02 | -4.78021E-02 | 8.976945E-03 | 3.218262E-03 | -1.996633E-04 | -4.360549E-04 | 7.66706E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.79 | mm | 0.0152 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.7144 for the last distance. There the rays do not meet: they come together
  0.3169 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
