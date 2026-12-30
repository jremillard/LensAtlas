# Infrared lens, 4 elements, 2.833 mm, f/2

- lens: US10209495B2/embodiment-5
- source: US10209495B2
- example: Embodiment 5, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.833
- f_number: 2
- half_field_deg: 39
- wavelength_um: 0.94
- reading: AI

## Description

An infrared lens by Newmax Technology from the patent "Four-piece infrared single wavelength lens
system". It has 4 elements with 8 aspheric surfaces. The focal length is 2.833 mm at f/2, with a
half field of 39 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the working wavelength near 0.94 µm, calculated from the printed focal
  lengths of the elements. The Abbe number is the printed one, at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 700 from surface 1.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.121 | air |  |
| 2 | infinity | -0.121 | air | stop |
| 3 | 1.699 | 0.461 | 1.6235 / 21.5 | asphere |
| 4 | 8.014 | 0.502 | air | asphere |
| 5 | -2.079 | 0.331 | 1.6235 / 21.5 | asphere |
| 6 | -2.048 | 0.21 | air | asphere |
| 7 | -1.289 | 0.549 | 1.6235 / 21.5 | asphere |
| 8 | -1.825 | 0.125 | air | asphere |
| 9 | 0.963 | 0.58 | 1.6235 / 21.5 | asphere |
| 10 | 0.975 | 0.63 | air | asphere |
| 11 | infinity | 0.3 | 1.517 / 64.2 | plane plate |
| 12 | infinity | 0.41 | air |  |

Materials are index / Abbe number: the index near 0.94 µm (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -6.9539 | 1.5452E-01 | -1.8212E-01 | 1.0848E-01 | -2.0799E-01 | 1.8599E-01 | -2.3929E-01 |
| 4 | -161.47 | -4.0875E-02 | -1.6816E-01 | 8.6652E-02 | -4.6537E-01 | 8.2521E-01 | -5.4007E-01 |
| 5 | 1.4684 | -3.7126E-02 | -7.3189E-01 | 9.1943E-01 | -2.3471E-01 | 1.0814E+00 | -1.0937E+00 |
| 6 | -0.17741 | 6.218E-01 | -1.8226E+00 | 2.1507E+00 | -1.3277E+00 | 8.7852E-01 | -3.5864E-01 |
| 7 | -13.206 | 6.6147E-01 | -1.521E+00 | 1.8803E+00 | -1.9667E+00 | 1.4209E+00 | -4.3929E-01 |
| 8 | -19.614 | -1.6333E-01 | 2.9764E-01 | -3.2596E-01 | 8.0799E-02 | 5.6231E-02 | -2.4589E-02 |
| 9 | -0.95041 | -3.6499E-01 | 1.9174E-01 | -1.048E-01 | 4.1133E-02 | -8.532E-03 | 6.85E-04 |
| 10 | -0.81754 | -3.3037E-01 | 1.2662E-01 | -4.263E-02 | 8.567E-03 | -8.48E-04 | 1.6E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.833 | mm | 0.017 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls this an infrared lens for a single wavelength but does not name the wavelength.
  The table prints indices at the d line (1.65), but the printed focal lengths of the single lenses
  and of the whole lens do not fit these. Over all embodiments they ask for 1.6235 in place of 1.65.
  The plastics with these numbers have about such indices near 0.94 µm. The lens is written with
  these calculated indices; the index of the filter plate is the printed one.
- The table was read by an AI from the text of the patent and traced before it was taken.
