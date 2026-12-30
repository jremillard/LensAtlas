# Wide-angle lens, 5 elements, 3 mm, f/2.48

- lens: US12487435B2/embodiment-2
- source: US12487435B2
- example: Embodiment 2, in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3
- f_number: 2.48
- half_field_deg: 45.38
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens from the patent "Optical lens assembly and photographing module". It has 5
elements and 10 aspheric surfaces. The focal length is 3 mm at f/2.48, with a half field of 45.38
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
- Half field: 45.38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop |
| 2 | 0.943 | 0.362 | 1.545 / 56 | element 1, asphere |
| 3 | 2.991 | 0.038 | air | asphere |
| 4 | 66.002 | 0.2 | 1.671 / 19.2 | element 2, asphere |
| 5 | 7.097 | 0.267 | air | asphere |
| 6 | -3.615 | 0.206 | 1.661 / 20.4 | element 3, asphere |
| 7 | -4.729 | 0.299 | air | asphere |
| 8 | -2.809 | 0.614 | 1.545 / 56 | element 4, asphere |
| 9 | -0.832 | 0.296 | air | asphere |
| 10 | -1.418 | 0.268 | 1.545 / 56 | element 5, asphere |
| 11 | 2.119 | 0.424 | air | asphere |
| 12 | infinity | 0.145 | 1.517 / 64.2 |  |
| 13 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.82076 | 2.6084E-02 | 1.9388E+00 | -1.9227E+01 | 1.3214E+02 | -6.5346E+02 | 2.2208E+03 | -4.807E+03 |
| 3 | -95.608 | 3.6235E-01 | -4.8791E+00 | 4.3276E+01 | -2.9022E+02 | 1.2299E+03 | -3.1892E+03 | 4.8166E+03 |
| 4 | 100.04 | -5.4675E-02 | 1.7821E+00 | -2.2844E+01 | 2.0556E+02 | -1.1929E+03 | 4.5296E+03 | -1.0725E+04 |
| 5 | 35.607 | 6.0494E-02 | 4.85E+00 | -6.2069E+01 | 5.0623E+02 | -2.3876E+03 | 6.3863E+03 | -8.3594E+03 |
| 6 | 35.457 | -1.6673E-01 | -2.3091E+00 | 2.9439E+01 | -2.0019E+02 | 6.8982E+02 | -5.5244E+02 | -3.7531E+03 |
| 7 | 6.888 | -2.396E-01 | 3.8865E-02 | -6.4364E-01 | 6.187E+00 | -2.256E+01 | 4.6095E+01 | -4.961E+01 |
| 8 | 0.90068 | -1.4428E-01 | 2.7951E-03 | 4.7068E-02 | 2.4178E-01 | -3.2285E-01 | 1.5835E-01 | -3.7077E-02 |
| 9 | -2.688 | -4.2948E-02 | -2.0548E-01 | 5.1707E-01 | -4.2332E-01 | 2.083E-01 | -1.1181E-01 | 5.7917E-02 |
| 10 | -10.994 | -2.0517E-01 | 1.9702E-01 | -6.4885E-02 | -1.1911E-02 | 1.9052E-02 | -7.7133E-03 | 1.6209E-03 |
| 11 | -28.092 | -7.9596E-02 | -2.9179E-03 | 5.1111E-02 | -5.3516E-02 | 2.8983E-02 | -9.2631E-03 | 1.7434E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 5.7978E+03 | -2.9595E+03 |
| 3 | -3.8454E+03 | 1.3165E+03 |
| 4 | 1.4262E+04 | -7.9974E+03 |
| 5 | 2.2204E+03 | 3.579E+03 |
| 6 | 1.1736E+04 | -1.0577E+04 |
| 7 | 2.3182E+01 | -2.7019E+00 |
| 8 | 5.1293E-03 | -5.5886E-04 |
| 9 | -1.7005E-02 | 1.9503E-03 |
| 10 | -1.8026E-04 | 8.4122E-06 |
| 11 | -1.7768E-04 | 7.5381E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
