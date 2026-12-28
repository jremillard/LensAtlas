# Miniature camera lens, 5 elements, 4.202 mm, f/1.8

- lens: US9746643B2/embodiment-4
- source: US9746643B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.202
- f_number: 1.8
- half_field_deg: 41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 4.202 mm at
f/1.8, with a half field of 41 degrees.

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
- Half field: 41 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.3 | air | stop |
| 2 | 2.265839504 | 0.808 | 1.565 / 58 | element 1, asphere |
| 3 | 8.690860795 | 0.527 | air | asphere |
| 4 | -14.22889489 | 0.631 | 1.565 / 58 | element 2, asphere |
| 5 | -3.30202588 | 0.271 | air | asphere |
| 6 | -0.74193412 | 0.248 | 1.65 / 21.4 | element 3, asphere |
| 7 | -1.22118858 | 0.095 | air | asphere |
| 8 | 2.525585268 | 0.942 | 1.583 / 30.2 | element 4, asphere |
| 9 | -2.774548403 | 0.496 | air | asphere |
| 10 | -1.98119395 | 0.33 | 1.583 / 30.2 | element 5, asphere |
| 11 | 15.86829171 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.13 |  |
| 13 | infinity | 0.611 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -4.728787 | 4.392605E-02 | -6.333093E-03 | -7.441343E-03 | 3.548797E-03 | 8.326414E-04 | -1.256193E-03 |
| 3 | 42.22615 | -2.062158E-02 | -2.351065E-02 | 6.071074E-03 | -2.670973E-03 | -4.372711E-03 | 1.537586E-03 |
| 4 | 50 | -5.859873E-02 | -1.252445E-02 | -2.37413E-02 | 6.261608E-03 | 4.237196E-03 | -3.182012E-03 |
| 5 | 3.764382 | -3.316115E-02 | -1.118568E-02 | -6.947542E-04 | -1.500384E-04 | 1.009977E-04 | -5.282669E-05 |
| 6 | -2.910285 | -5.589003E-03 | 6.168325E-03 | -3.262817E-03 | -2.666052E-03 | -1.629242E-04 | 5.81422E-04 |
| 7 | -4.123579 | 1.456808E-02 | 1.274874E-03 | 4.514663E-04 | -1.264821E-03 | -1.529002E-04 | 3.704809E-04 |
| 8 | -29.04585 | -2.741635E-02 | 2.95249E-03 | 1.535417E-04 | -2.13791E-04 | -1.109131E-04 | 3.017712E-05 |
| 9 | -1.199052 | 2.313903E-03 | 2.012551E-04 | 1.209695E-03 | 7.308202E-06 | -7.127287E-05 | 5.157536E-06 |
| 10 | -0.5274462 | 1.518794E-02 | -2.417287E-03 | 6.902244E-04 | 1.230465E-04 | -1.462315E-06 | -5.829476E-06 |
| 11 | 7.326749 | -1.469343E-02 | 2.200914E-04 | -3.833093E-05 | 2.764342E-06 | 4.286407E-08 | -1.415128E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.202 | mm | 0.0168 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.172 | mm | 0.0414 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.431 | mm | 0.0594 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.629 | mm | 0.029 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.413 | mm | 0.0193 | printed | TABLE-US-00011 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.983 | mm | 0.0239 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
