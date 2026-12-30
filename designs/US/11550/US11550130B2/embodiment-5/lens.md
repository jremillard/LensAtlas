# Miniature camera lens, 8 elements

- lens: US11550130B2/embodiment-5
- source: US11550130B2
- example: Embodiment 5, in text.md
- type: miniature camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: 39.99
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing module including six lenses of −+−++−, −+++−+, −++++−, −+++−− or +−+−++ refractive
powers". It has 8 elements and 10 aspheric surfaces. The patent prints no focal length; the table gives 2.948 mm, with a half field
of 39.99 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.05 behind surface 7, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 39.993 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.141559685 | 2.49 | 2.002 / 19.32 | element 1 |
| 2 | -14.07741511 | 0.025 | air |  |
| 3 | 10000 | 0.025 | air |  |
| 4 | -56.85251541 | 0.648 | 1.584 / 29.89 | element 2, asphere |
| 5 | -2.233124039 | 0.025 | air | asphere |
| 6 | 10000 | 2.7 | 1.773 / 49.62 | element 3 |
| 7 | 10000 | 0.1 | air |  |
| 8 | 39.98145881 | 0.761 | 1.544 / 56.09 | element 4, asphere |
| 9 | -4.782707354 | -0.13 | air | asphere |
| 10 | 6.380979398 | 0.8 | 1.515 / 56.55 | element 5, asphere |
| 11 | -10.41205453 | 0.062 | air | asphere |
| 12 | -4.802121617 | 0.8 | 1.544 / 56.09 | element 6, asphere |
| 13 | -5.127469422 | 0.128 | air | asphere |
| 14 | -1.630877563 | 0.8 | 1.661 / 20.39 | element 7, asphere |
| 15 | -2.116458614 | 0.05 | air | asphere |
| 16 | infinity | 0.215 | 1.517 / 64.13 | element 8 |
| 17 | infinity | 1.73 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | -32.15077 | 2.149395E-02 | -1.444853E-02 | 7.420117E-02 | -1.221903E-01 | 1.185145E-01 | -5.880356E-02 | 1.184292E-02 |
| 5 | -0.7636205 | 2.766981E-02 | 2.919632E-02 | -6.423816E-02 | 1.04897E-01 | -9.062776E-02 | 4.322191E-02 | -8.363963E-03 |
| 8 | 0.00000003878958 | 3.788099E-02 | 3.440809E-02 | -5.403236E-02 | 3.743073E-02 | -1.63912E-02 | 4.358374E-03 | -5.327385E-04 |
| 9 | 7.124443 | -5.745587E-03 | 3.517147E-01 | -4.710817E-01 | 2.871872E-01 | -9.049588E-02 | 1.355124E-02 | -6.567764E-04 |
| 10 | -1.227356 | -1.919093E-02 | 1.62843E-01 | -2.061262E-01 | 9.931891E-02 | -1.333106E-02 | -3.859533E-03 | 9.971674E-04 |
| 11 | -55.64471 | -1.008863E-02 | -2.39942E-01 | 5.312531E-01 | -4.972461E-01 | 2.426116E-01 | -6.158163E-02 | 6.537202E-03 |
| 12 | 7.106907 | -4.663305E-02 | 2.024395E-01 | -1.49063E-01 | 4.726705E-02 | -1.171891E-02 | 2.908081E-03 | -2.247838E-04 |
| 13 | 5.276954 | -6.102482E-01 | 1.161389E+00 | -1.073806E+00 | 5.600091E-01 | -1.678632E-01 | 2.639784E-02 | -1.562568E-03 |
| 14 | -0.2049695 | -4.791887E-01 | 1.189609E+00 | -1.191766E+00 | 6.979163E-01 | -2.433602E-01 | 4.668541E-02 | -3.734914E-03 |
| 15 | -1.4365 | 6.815756E-02 | 1.686681E-03 | 1.331267E-01 | -1.798626E-01 | 1.148025E-01 | -3.714385E-02 | 4.805747E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 1.73 | mm | 0.059 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 2.948 mm follows from the table.
