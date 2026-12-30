# Infrared lens, 4 elements, 2.51 mm, f/1.96

- lens: US10564393B2/embodiment-2
- source: US10564393B2
- example: Embodiment 2, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.51
- f_number: 1.96
- half_field_deg: 44.2
- wavelength_um: 0.94
- reading: AI

## Description

An infrared lens by Newmax Technology from the patent "Four-piece infrared single wavelength lens
system". It has 4 elements with 8 aspheric surfaces. The focal length is 2.51 mm at f/1.96, with a
half field of 44.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the working wavelength near 0.94 µm, calculated from the printed focal
  lengths of the elements. The Abbe number is the printed one, at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 350 from surface 1.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 1.748 | 0.395 | 1.6127 / 24 | asphere |
| 3 | 3.853 | 0.075 | air | asphere |
| 4 | infinity | 0.425 | air | stop |
| 5 | -13.624 | 0.414 | 1.6127 / 24 | asphere |
| 6 | -7.044 | 0.244 | air | asphere |
| 7 | -1.683 | 0.79 | 1.6127 / 24 | asphere |
| 8 | -0.829 | 0.032 | air | asphere |
| 9 | 1.27 | 0.402 | 1.6127 / 24 | asphere |
| 10 | 0.668 | 0.671 | air | asphere |
| 11 | infinity | 0.3 | 1.517 / 64.2 | plane plate |
| 12 | infinity | 0.4 | air |  |

Materials are index / Abbe number: the index near 0.94 µm (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.7067 | 3.1501E-02 | 1.0523E-01 | -4.9762E-01 | 1.2243E+00 | -1.6974E+00 | 8.2512E-01 |
| 3 | -34.722 | 7.5638E-02 | -3.3841E-01 | 1.0715E+00 | -2.4651E+00 | 1.0106E+00 | 1.6373E+00 |
| 5 | 319.53 | -2.2843E-01 | -1.8532E-01 | -1.2821E-01 | -2.8022E-01 | -2.7457E-02 | -1.5936E+00 |
| 6 | 20.415 | -1.4221E-01 | -5.4287E-02 | -3.5515E-01 | 8.0429E-01 | -9.1044E-01 | 3.8687E-01 |
| 7 | 0.64636 | 1.0126E-01 | -1.832E-01 | -9.4963E-02 | 6.0474E-01 | -4.6538E-01 | 1.1184E-01 |
| 8 | -1.1237 | 1.8602E-01 | -2.9504E-01 | 1.5469E-01 | -7.1032E-03 | -7.3579E-04 | -2.4339E-03 |
| 9 | -7.7196 | 2.8056E-02 | -2.2412E-01 | 2.1715E-01 | -1.0318E-01 | 2.4084E-02 | -2.2056E-03 |
| 10 | -3.5453 | -9.1849E-02 | 1.2143E-02 | 1.031E-02 | -6.4022E-03 | 1.333E-03 | -9.8358E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.51 | mm | 0.01506 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls this an infrared lens for a single wavelength but does not name the wavelength.
  The table prints indices at the d line (1.636), but the printed focal lengths of the single lenses
  and of the whole lens do not fit these. Over all embodiments they ask for 1.6127 in place of
  1.636. The plastics with these numbers have about such indices near 0.94 µm. The lens is written
  with these calculated indices; the index of the filter plate is the printed one.
- The table prints two numbers for the space behind the stop, 0.416 in all embodiments and 0.425 mm.
  The second one is taken: with it the focal length and the image distance come out as printed in
  all embodiments, with the first one they do not.
- The table was read by an AI from the text of the patent and traced before it was taken.
