# Infrared lens, 4 elements, 2.853 mm, f/2

- lens: US10209495B2/embodiment-3
- source: US10209495B2
- example: Embodiment 3, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.853
- f_number: 2
- half_field_deg: 38.45
- wavelength_um: 0.94
- reading: AI

## Description

An infrared lens by Newmax Technology from the patent "Four-piece infrared single wavelength lens
system". It has 4 elements with 8 aspheric surfaces. The focal length is 2.853 mm at f/2, with a
half field of 38.45 degrees.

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
- Half field: 38.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.121 | air |  |
| 2 | infinity | -0.121 | air | stop |
| 3 | 1.658 | 0.474 | 1.6235 / 21.5 | asphere |
| 4 | 7.506 | 0.533 | air | asphere |
| 5 | -2.004 | 0.3 | 1.6235 / 21.5 | asphere |
| 6 | -1.974 | 0.181 | air | asphere |
| 7 | -1.201 | 0.539 | 1.6235 / 21.5 | asphere |
| 8 | -1.717 | 0.122 | air | asphere |
| 9 | 0.956 | 0.55 | 1.6235 / 21.5 | asphere |
| 10 | 0.987 | 0.696 | air | asphere |
| 11 | infinity | 0.3 | 1.517 / 64.2 | plane plate |
| 12 | infinity | 0.365 | air |  |

Materials are index / Abbe number: the index near 0.94 µm (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -6.5773 | 1.5843E-01 | -1.7707E-01 | 1.1092E-01 | -2.1334E-01 | 2.2615E-01 | -2.7894E-01 |
| 4 | -112.42 | -4.3452E-02 | -1.552E-01 | 1.2185E-01 | -4.9657E-01 | 5.9533E-01 | -2.5551E-01 |
| 5 | 1.7359 | -5.8098E-02 | -7.2591E-01 | 9.8246E-01 | -2.5189E-01 | 9.3169E-01 | -9.1004E-01 |
| 6 | -0.38612 | 6.2426E-01 | -1.8306E+00 | 2.1229E+00 | -1.3213E+00 | 9.1464E-01 | -3.5629E-01 |
| 7 | -12.6 | 6.5756E-01 | -1.5397E+00 | 1.8805E+00 | -1.968E+00 | 1.4189E+00 | -4.4245E-01 |
| 8 | -18.991 | -1.8488E-01 | 3.0786E-01 | -3.2318E-01 | 7.7491E-02 | 5.3237E-02 | -2.3297E-02 |
| 9 | -0.98415 | -3.6354E-01 | 1.8958E-01 | -1.0438E-01 | 4.1272E-02 | -8.517E-03 | 6.74E-04 |
| 10 | -0.83364 | -3.2663E-01 | 1.242E-01 | -4.2199E-02 | 8.644E-03 | -8.39E-04 | 1.3E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.853 | mm | 0.01712 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls this an infrared lens for a single wavelength but does not name the wavelength.
  The table prints indices at the d line (1.65), but the printed focal lengths of the single lenses
  and of the whole lens do not fit these. Over all embodiments they ask for 1.6235 in place of 1.65.
  The plastics with these numbers have about such indices near 0.94 µm. The lens is written with
  these calculated indices; the index of the filter plate is the printed one.
- The table was read by an AI from the text of the patent and traced before it was taken.
