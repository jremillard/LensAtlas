# Wide-angle lens, 5 elements, 2.1 mm, f/2.25

- lens: US11803033B2/embodiment-3
- source: US11803033B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.1
- f_number: 2.25
- half_field_deg: 59.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Raytech Optical (Changzhou) Co., Ltd. from the patent "Camera optical lens". It
has 5 elements and 10 aspheric surfaces. The focal length is 2.1 mm at f/2.25, with a half field of
59.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.622 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 0.942 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 59.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.942 | air | printed place of the stop |
| 2 | -3.462 | 0.32 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -9.13 | 0.623 | air | 2 in the patent, asphere |
| 4 | 5.588 | 0.758 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | -1.644 | 0.152 | air | 4 in the patent, asphere |
| 6 | 10.041 | 0.23 | 1.661 / 20.53 | 5 in the patent, element 3, asphere |
| 7 | 5.473 | 0.195 | air | 6 in the patent, asphere |
| 8 | -1.869 | 1.08 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | -0.925 | 0.129 | air | 8 in the patent, asphere |
| 10 | 1.262 | 0.471 | 1.67 / 19.39 | 9 in the patent, element 5, asphere |
| 11 | 0.672 | 0.5 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 | 11 in the patent |
| 13 | infinity | 0.442 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -9.7293 | 2.9887E-01 | -1.6588E-01 | -1.3831E-01 | 5.7081E-01 | -7.4087E-01 | 5.3151E-01 | -2.2409E-01 |
| 3 | -14.718 | 5.4245E-01 | -1.8175E+00 | 1.2986E+01 | -5.9768E+01 | 1.6613E+02 | -2.7805E+02 | 2.738E+02 |
| 4 | 2.0671 | 5.6599E-01 | -1.3779E+01 | 1.8523E+02 | -1.5211E+03 | 7.8567E+03 | -2.5609E+04 | 5.0934E+04 |
| 5 | -7.0325 | 1.9033E-02 | -5.7993E+00 | 5.0865E+01 | -2.5308E+02 | 7.866E+02 | -1.5563E+03 | 1.9041E+03 |
| 6 | -3.7578 | 1.7544E-01 | -4.5434E+00 | 2.1523E+01 | -6.0209E+01 | 1.0869E+02 | -1.3058E+02 | 1.025E+02 |
| 7 | 5.7182 | 5.349E-01 | -4.1183E+00 | 1.3598E+01 | -2.7755E+01 | 3.7131E+01 | -3.2533E+01 | 1.7877E+01 |
| 8 | -4.7017 | 4.8558E-01 | -1.3106E+00 | 1.4592E+00 | 1.7542E-01 | -1.9126E+00 | 1.9212E+00 | -9.5011E-01 |
| 9 | -2.484 | -3.8261E-01 | 1.468E+00 | -4.0506E+00 | 6.9109E+00 | -7.5145E+00 | 5.1798E+00 | -2.1623E+00 |
| 10 | -14.533 | -4.4619E-02 | -1.3724E-01 | 1.2421E-01 | -6.1887E-02 | 1.7949E-02 | -3.0986E-03 | 4.5359E-04 |
| 11 | -4.0219 | -1.2965E-01 | 7.9056E-02 | -5.1282E-02 | 2.743E-02 | -1.0339E-02 | 2.5284E-03 | -3.7879E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 5.3163E-02 | -5.7312E-03 |
| 3 | -1.4513E+02 | 3.1711E+01 |
| 4 | -5.6272E+04 | 2.6449E+04 |
| 5 | -1.3162E+03 | 3.9401E+02 |
| 6 | -4.8323E+01 | 1.0494E+01 |
| 7 | -5.5539E+00 | 7.4039E-01 |
| 8 | 2.5802E-01 | -3.2105E-02 |
| 9 | 4.9458E-01 | -4.7346E-02 |
| 10 | -6.2921E-05 | 3.8283E-06 |
| 11 | 3.139E-05 | -1.0923E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.1 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 59.9 deg | 2.94 | mm | 0.0588 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Corrected on 2026-12-30: the stop is 0.622 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 0.942 leads there. At half to two thirds of the field the
  light spot is now 4.2 micrometers (rms radius); before, it was 8.5.
