# Miniature camera lens, 5 elements, 0.89 mm, f/2

- lens: US9036269B2/example-6
- source: US9036269B2
- example: Example 6, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.89
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging
apparatus". It has 5 elements and 8 aspheric surfaces. The focal length is 0.89 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.178 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.408 | 1.4 | 1.7725 / 49.6 | element 1 |
| 2 | 4 | 2.475 | air |  |
| 3 | -1.278 | 1.079 | 1.53391 / 55.9 | element 2, asphere |
| 4 | -4.751 | 0.435 | air | asphere |
| 5 | 5.334 | 1.916 | 1.6335 / 23.6 | element 3, asphere |
| 6 | 45.812 | 0.356 | air | asphere |
| 7 | infinity | 0.049 | air | stop |
| 8 | 6.161 | 1.589 | 1.53391 / 55.9 | element 4, asphere |
| 9 | -0.74 | 0.08 | air | asphere |
| 10 | -0.9 | 0.441 | 1.6335 / 23.6 | element 5, asphere |
| 11 | -1.361 | 2.012258 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 3.524498E-01 | -1.044993E-01 | 8.048027E-03 | -3.174982E-04 | -3.391149E-03 | 1.635585E-03 | 1.552534E-04 |
| 4 | -1 | 7.989919E-01 | -5.663033E-01 | 2.382772E-01 | 4.323168E-01 | -8.412983E-02 | -3.533945E-01 | -7.439558E-02 |
| 5 | -1 | 3.65115E-01 | -4.1303E-01 | 3.849733E-01 | 7.16368E-02 | -4.238448E-01 | 3.310835E-01 | -1.108394E-01 |
| 6 | -1 | -4.655623E-02 | 3.429548E-01 | -4.530138E-01 | 3.098542E-02 | 8.003525E-01 | -5.792977E-01 | -6.312032E-02 |
| 8 | -1 | -1.623173E-01 | 1.512853E+00 | -8.157718E+00 | 2.806116E+01 | -6.06127E+01 | 1.196912E+02 | -4.003859E+02 |
| 9 | -1 | -9.11181E-02 | 7.762031E-02 | 1.976173E+00 | -4.237071E+00 | 1.846252E+00 | 1.131017E+00 | 1.722891E+00 |
| 10 | -1 | -4.879146E-03 | -5.097085E-01 | 2.813067E+00 | -4.679813E+00 | 1.983409E+00 | 7.826555E-01 | 1.218952E+00 |
| 11 | -1 | 4.663454E-02 | -6.308846E-01 | 2.349505E+00 | -4.187304E+00 | 2.228751E+00 | 1.04034E+00 | 1.295411E+00 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -6.014004E-05 | -1.387944E-05 | -4.003721E-06 | -1.737582E-06 | 1.118464E-06 | -7.032009E-08 | 5.981E-08 |
| 4 | 9.539393E-02 | 7.700832E-02 | -1.350166E-02 | 1.908142E-02 | -1.050076E-02 | -4.835253E-03 | -8.781092E-03 |
| 5 | 3.830496E-02 | -3.550636E-02 | 1.008123E-02 | -6.452826E-03 | 6.189673E-03 | 4.621763E-03 | 1.551225E-03 |
| 6 | -2.349675E-01 | 1.912835E-01 | 9.258604E-01 | -1.532484E+00 | 9.534326E-01 | -5.898509E-01 | 6.925632E-01 |
| 8 | 7.954933E+02 | 1.175057E+03 | -8.62928E+03 | 1.404758E+04 | -5.284112E+03 | 6.189004E+03 | -3.938952E+04 |
| 9 | -2.135716E+00 | -5.591724E+00 | 8.177616E+00 | -2.360695E+00 | -2.254872E-01 | -3.138562E-01 | 2.629516E-01 |
| 10 | -1.020532E+00 | -5.820776E+00 | 8.005213E+00 | -1.893193E+00 | -1.963544E-01 | -8.770561E-01 | -7.417069E-02 |
| 11 | -1.816854E+00 | -5.828777E+00 | 7.809661E+00 | -1.798908E+00 | 1.920924E-03 | -7.094354E-01 | 9.144957E-02 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 1.546138E-09 | -6.107714E-09 | -8.779158E-10 | 3.396878E-10 |
| 4 | 1.622368E-03 | 1.372453E-03 | 2.029179E-03 | -9.366952E-04 |
| 5 | -3.391123E-03 | -1.93551E-04 | -6.763937E-04 | 5.831153E-04 |
| 6 | -1.022029E+00 | 2.165629E-01 | 1.206105E+00 | -7.387666E-01 |
| 8 | 1.832155E+04 | 1.01778E+05 | -1.487501E+05 | 6.038908E+04 |
| 9 | -1.269368E+00 | 1.417278E+00 | -2.698764E-01 | -9.408334E-02 |
| 10 | -5.162215E-01 | 1.142494E+00 | -2.57536E-01 | -8.922199E-02 |
| 11 | -4.901532E-01 | 8.734231E-01 | -3.563668E-01 | 2.907484E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.89 | mm | 0.006 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
