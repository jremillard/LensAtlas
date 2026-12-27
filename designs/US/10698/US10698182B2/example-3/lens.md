# Camera lens, 10 elements, 18.588 mm, f/2.07

- lens: US10698182B2/example-3
- source: US10698182B2
- example: Example 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.588
- f_number: 2.07
- half_field_deg: 42.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
10 elements and 4 aspheric surfaces. The focal length is 18.588 mm at f/2.07, with a half field of
42.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.50342 | 1 | 1.51299 / 65.69 | element 1 |
| 2 | 11.49413 | 5.941 | air |  |
| 3 | 99.991 | 2.7 | 1.5168 / 64.2 | element 2, asphere |
| 4 | -1389.25233 | 3.5 | air | asphere |
| 5 | -74.06658 | 1.51 | 1.64769 / 33.79 | element 3 |
| 6 | 14.67807 | 4.277 | 1.883 / 39.22 | element 4 |
| 7 | -35.13863 | 4.87 | air |  |
| 8 | infinity | 3 | air | stop |
| 9 | -22.12474 | 2.2 | 1.9027 / 31 | element 5, asphere |
| 10 | -55.55281 | 0.258 | air | asphere |
| 11 | infinity | 4.948 | 1.6968 / 55.53 | element 6 |
| 12 | -11.26472 | 0.82 | 1.58144 / 40.75 | element 7 |
| 13 | 32.84965 | 5.04 | 1.7725 / 49.6 | element 8 |
| 14 | -15.85999 | 4.147 | air |  |
| 15 | -100.00001 | 0.54 | 1.74 / 28.3 | element 9 |
| 16 | 33.22344 | 5 | air |  |
| 17 | 52.72759 | 2.1 | 1.618 / 63.33 | element 10 |
| 18 | infinity | 11.02 | air |  |
| 19 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 20 | infinity | 1.002 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 7.7300378E-04 | -7.229509E-04 | 4.7902748E-04 | -2.3512334E-04 | 8.5796401E-05 | -2.1703166E-05 | 3.4588742E-06 |
| 4 | 0 | -1.8359454E-05 | 4.8038339E-05 | 5.9677393E-06 | -8.4202945E-06 | 2.4065237E-06 | -3.6827828E-07 | 4.5209022E-08 |
| 9 | 0 | 2.5097885E-05 | 2.570199E-04 | -8.6417181E-05 | 3.8565573E-05 | -3.2098647E-06 | -2.8911666E-06 | 6.5107628E-07 |
| 10 | 0 | 3.5069803E-04 | 6.658355E-05 | 5.8705351E-06 | 3.8295096E-05 | -1.0196699E-05 | -2.5991662E-06 | 1.2402944E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -2.9517025E-07 | 8.2418753E-09 | -4.7675643E-10 | 2.5014909E-10 | -2.503471E-11 | -3.0010624E-13 | 1.6921631E-13 |
| 4 | -4.2040518E-09 | 8.3677679E-11 | -3.7883575E-11 | 9.0332641E-12 | 9.4318896E-13 | -2.3456068E-13 | 2.9627946E-15 |
| 9 | 1.0886069E-07 | -4.7619602E-08 | -7.5044432E-10 | 1.9037019E-09 | -9.5259692E-11 | -4.0330521E-11 | 2.3665181E-12 |
| 10 | 5.542416E-08 | -7.6211985E-08 | 2.8373743E-09 | 2.6407122E-09 | -2.0920502E-10 | -5.2981175E-11 | 5.5909004E-12 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | -8.4889752E-15 | 1.0993931E-16 | 0 | 0 |
| 4 | 5.0721896E-17 | 1.6446245E-16 | -1.0336468E-17 | 0 |
| 9 | 4.7236667E-13 | 4.673668E-14 | -1.9598345E-14 | 1.1750661E-15 |
| 10 | 5.6133338E-13 | -6.8998305E-14 | -2.552273E-15 | 3.4271631E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.588 | mm | 0.0744 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 13.9 | mm | 0.0556 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 15.1984). The patent means something else, or the number was misread.
