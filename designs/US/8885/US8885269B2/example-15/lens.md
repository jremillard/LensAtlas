# Miniature camera lens, 5 elements, 3.73 mm, f/2

- lens: US8885269B2/example-15
- source: US8885269B2
- example: Example 15, TABLE-US-00029 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.73
- f_number: 2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
including the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is 3.73 mm
at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.179 behind surface 1, as printed in the patent.
- F-number 2 (focal length divided by entrance pupil diameter).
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
| 1 | 0.497647 | -3.072097E-02 | 2.757469E-01 | -1.33091E+00 | 3.097776E+00 | -3.262985E+00 | 7.420243E-01 | -1.015817E+00 | 4.569933E+00 | 7.241762E-03 | -1.026178E+01 | 8.888375E+00 | 4.167281E-01 | -2.897609E+00 | 7.07198E-01 | 5.393539E-02 |
| 2 | 11.41475 | -2.602348E-02 | 4.949839E-02 | -2.326016E-01 | -7.195935E-02 | 8.950806E-01 | -8.288637E-01 | -1.1873E+00 | 2.152353E+00 | -6.369767E-01 | 6.342884E-01 | -1.907689E+00 | -1.618794E-01 | 3.044418E+00 | -2.43068E+00 | 5.945957E-01 |
| 3 | -44.07906 | 1.401059E-03 | -1.272296E-01 | 2.147625E-01 | -2.649255E+00 | 1.640777E+01 | -5.531488E+01 | 1.015227E+02 | -7.953762E+01 | -4.279835E+01 | 1.361115E+02 | -7.153256E+01 | -5.257944E+01 | 7.93455E+01 | -3.377276E+01 | 4.580785E+00 |
| 4 | -12.31747 | -1.78083E-02 | -9.001265E-02 | 7.122426E-01 | -2.35242E+00 | 3.573598E+00 | -1.894699E+00 | -9.211671E-01 | 9.484434E-01 | -7.09765E-01 | 2.940502E+00 | -2.454394E+00 | -1.092824E+00 | 2.22695E+00 | -8.561785E-01 | 6.503408E-02 |
| 5 | -3.567377 | -7.730697E-02 | 9.948377E-02 | -3.413315E-01 | 1.806301E-01 | 7.402249E-01 | -9.245629E-01 | -1.967446E-01 | 5.095818E-01 | 2.590837E-01 | -2.303319E-01 | -1.79709E-01 | -3.453064E-02 | 2.084775E-01 | -7.327978E-02 | -1.908237E-03 |
| 6 | -50.06128 | 2.663676E-02 | -4.074728E-01 | 8.008049E-01 | -1.094733E+00 | 6.945347E-01 | 1.405393E-01 | -5.651447E-01 | 4.448564E-01 | -1.10668E-01 | -2.257454E-01 | 2.389085E-01 | 7.339123E-02 | -2.253947E-01 | 1.209604E-01 | -2.138528E-02 |
| 7 | -32.15963 | 3.968477E-02 | -1.127304E-01 | 1.806688E-01 | 1.025398E-02 | -3.463652E-01 | 2.435023E-01 | 1.395872E-01 | -2.305921E-01 | 5.685009E-02 | 3.187587E-02 | -2.117584E-02 | 6.447444E-03 | 1.153045E-03 | -2.255612E-03 | 5.50053E-04 |
| 8 | -5.136747 | -4.927098E-02 | 2.072801E-02 | 1.737332E-01 | -2.666521E-01 | 2.699485E-01 | -5.849633E-02 | -1.688684E-01 | 1.350083E-01 | -4.106567E-02 | 1.750486E-02 | -6.741205E-03 | -2.888105E-03 | 2.694169E-03 | -5.861937E-04 | 3.321785E-05 |
| 9 | -21.62039 | -2.145304E-02 | -4.200529E-01 | 2.644855E-01 | 2.574173E-01 | -3.620506E-01 | 9.62856E-02 | 3.232014E-02 | 1.249066E-02 | -2.895427E-02 | 7.448304E-03 | 1.918778E-03 | -1.00258E-03 | 8.215789E-05 | 7.76491E-06 | -2.889874E-07 |
| 10 | -5.541915 | 7.513916E-02 | -2.923532E-01 | 1.972754E-01 | -2.218075E-02 | -9.052269E-03 | -2.145713E-02 | 1.536119E-02 | 1.250624E-03 | -3.28515E-03 | 3.378531E-04 | 4.137981E-04 | -1.424029E-04 | 9.492726E-06 | 2.115518E-06 | -2.670558E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.73 | mm | 0.0149 | printed | TABLE-US-00029 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
- Unclear: off the axis the rays do not meet although the values agree with the text of the patent.
  At least two aspheric terms must be misprinted; it is not settled which. A3 of surface 4 is
  printed with one digit less than all others (-1.78083E-02). The page image is needed.
