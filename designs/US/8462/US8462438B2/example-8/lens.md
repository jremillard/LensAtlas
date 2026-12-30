# Projection lens, 8 elements, 1 mm, f/1.4

- lens: US8462438B2/example-8
- source: US8462438B2
- example: Example 8, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.4
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujifilm from the patent "Lens for projection and projection-type display
apparatus". It has 8 elements with 6 aspheric surfaces. The focal length is 1 mm at f/1.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.847 behind surface 6, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.979 | 0.09 | 1.5714 / 53.0 |  |
| 2 | 1.041 | 0.28 | air |  |
| 3 | 1.737 | 0.13 | 1.491 / 57.6 | asphere |
| 4 | 0.917 | 1.2 | air | asphere |
| 5 | 2.642 | 0.25 | 1.834 / 37.2 |  |
| 6 | -6.238 | 1.73 | air |  |
| 7 | -1.109 | 0.06 | 1.7847 / 26.3 |  |
| 8 | 3.63 | 0.01 | air |  |
| 9 | 4.383 | 0.31 | 1.5891 / 61.1 |  |
| 10 | -1.958 | 0.02 | air |  |
| 11 | 3.791 | 0.64 | 1.5163 / 64.1 | asphere |
| 12 | -1.296 | 0.01 | air | asphere |
| 13 | 2.104 | 0.36 | 1.491 / 57.6 | asphere |
| 14 | infinity | 0.7 | air | asphere |
| 15 | infinity | 1.63 | 1.5163 / 64.1 |  |
| 16 | infinity | -0.004513671 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -8.1378E-02 | 1.1302E-01 | -4.911E-01 | 8.5615E-01 | -1.8103E-01 | -5.8296E-01 | -2.8577E-01 | 3.9348E-01 | 7.6099E-01 | 1.96E-01 | -9.1009E-01 | 9.3336E-02 |
| 4 | 0 | -6.2113E-02 | -3.4139E-01 | 6.278E-01 | -1.0743E+00 | 2.0796E-01 | 7.0159E-01 | 1.0821E-01 | -1.063E+00 | -1.3032E+00 | 1.0621E+00 | 4.2923E+00 | -4.2532E+00 |
| 11 | 0 | 0 | 8.4594E-02 | -5.997E-02 | -2.4281E-02 | 2.5528E-03 | 5.8472E-03 | 1.7121E-03 | -1.7548E-03 | 0 | 0 | 0 | 0 |
| 12 | 0 | 0 | 6.2234E-02 | -1.39E-02 | 5.9951E-03 | 4.9033E-03 | 2.844E-03 | 2.7248E-03 | 3.1935E-03 | 0 | 0 | 0 | 0 |
| 13 | 0 | 0 | -1.0251E-01 | -1.3675E-01 | 4.8353E-02 | -2.1652E-02 | -4.6927E-02 | -2.6053E-02 | 3.1629E-02 | 5.743E-03 | 8.0827E-03 | 2.1706E-03 | 1.5645E-03 |
| 14 | 0 | 0 | -9.6891E-02 | -1.1247E-01 | 2.6821E-02 | 4.7459E-02 | -5.3018E-02 | -2.8285E-02 | 2.7481E-02 | 2.2785E-03 | 2.6024E-03 | -1.9497E-04 | 3.031E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.01 | printed | Table 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The spaces are printed with two decimals only, so the calculated focal length can differ by up to
  1 %.
- Misprint corrected: the aspheric surfaces of the last two lenses are printed as 12 to 15, one too
  high (the other examples have a mask in front of them, this one has none). They are surfaces 11 to
  14; only then is the image sharp.
- Stop: the text says that the display side is telecentric. The stop is put where a ray that is
  parallel to the axis there crosses the axis.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
