# Miniature camera lens, 8 elements, not given mm, f/2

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
- f_number: 2
- half_field_deg: 39.99
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing module including six lenses of −+−++−, −+++−+, −++++−, −+++−− or +−+−++ refractive
powers". It has 8 elements and 10 aspheric surfaces. The patent prints no focal length; the table
gives 2.948 mm, with a half field of 39.99 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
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
| 7 | 10000 | 0.1 | air | stop |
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
| 4 | -32.15077 | 0.02149395 | -0.01444853 | 0.07420117 | -0.1221903 | 0.1185145 | -0.05880356 | 0.01184292 |
| 5 | -0.7636205 | 0.02766981 | 0.02919632 | -0.06423816 | 0.104897 | -0.09062776 | 0.04322191 | -0.008363963 |
| 8 | 3.878958e-08 | 0.03788099 | 0.03440809 | -0.05403236 | 0.03743073 | -0.0163912 | 0.004358374 | -0.0005327385 |
| 9 | 7.124443 | -0.005745587 | 0.3517147 | -0.4710817 | 0.2871872 | -0.09049588 | 0.01355124 | -0.0006567764 |
| 10 | -1.227356 | -0.01919093 | 0.162843 | -0.2061262 | 0.09931891 | -0.01333106 | -0.003859533 | 0.0009971674 |
| 11 | -55.64471 | -0.01008863 | -0.239942 | 0.5312531 | -0.4972461 | 0.2426116 | -0.06158163 | 0.006537202 |
| 12 | 7.106907 | -0.04663305 | 0.2024395 | -0.149063 | 0.04726705 | -0.01171891 | 0.002908081 | -0.0002247838 |
| 13 | 5.276954 | -0.6102482 | 1.161389 | -1.073806 | 0.5600091 | -0.1678632 | 0.02639784 | -0.001562568 |
| 14 | -0.2049695 | -0.4791887 | 1.189609 | -1.191766 | 0.6979163 | -0.2433602 | 0.04668541 | -0.003734914 |
| 15 | -1.4365 | 0.06815756 | 0.001686681 | 0.1331267 | -0.1798626 | 0.1148025 | -0.03714385 | 0.004805747 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 1.73 | mm | 0.059 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this
  example. The lens was taken because real rays focus sharply at the image plane that the printed
  distances give.
- Focal length: 2.948 mm follows from the table.
- The patent prints a focal length of 2.761 mm for this embodiment. It does not follow from the
  table, which gives 2.948 mm, although the printed image distance does. The cause is not known.
