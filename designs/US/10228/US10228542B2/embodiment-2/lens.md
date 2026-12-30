# Infrared lens, 4 elements, 4.445 mm, f/2.4

- lens: US10228542B2/embodiment-2
- source: US10228542B2
- example: Embodiment 2, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.445
- f_number: 2.4
- half_field_deg: 34
- wavelength_um: 0.94
- reading: AI

## Description

An infrared lens by Newmax Technology from the patent "Four-piece infrared single wavelength lens
system". It has 4 elements with 8 aspheric surfaces. The focal length is 4.445 mm at f/2.4, with a
half field of 34 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the working wavelength near 0.94 µm, calculated from the printed focal
  lengths of the elements. The Abbe number is the printed one, at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 800 from surface 1.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 1.274 | 0.78 | 1.5364 / 56.000 | asphere |
| 3 | 2.767 | 0.264 | air | asphere |
| 4 | infinity | 0.092 | air | stop |
| 5 | 29.428 | 0.329 | 1.6162 / 23.970 | asphere |
| 6 | 70.818 | 0.451 | air | asphere |
| 7 | -3.463 | 0.435 | 1.5364 / 56.000 | asphere |
| 8 | -3.246 | 0.662 | air | asphere |
| 9 | -6.03 | 0.671 | 1.5364 / 56.000 | asphere |
| 10 | 3.525 | 0.529 | air | asphere |
| 11 | infinity | 0.21 | 1.51 / 64.167 | plane plate |
| 12 | infinity | 0.077 | air |  |

Materials are index / Abbe number: the index near 0.94 µm (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0.36889 | -6.2078E-03 | -6.72E-02 | 1.1158E-01 | -1.0965E-01 | 3.4886E-02 |
| 3 | -2.4207 | 8.5293E-02 | -1.6764E-01 | 8.0729E-01 | -1.4196E+00 | 1.2978E+00 |
| 5 | 46.622 | -2.9603E-02 | -1.6155E-01 | 6.1796E-01 | -8.6181E-01 | 6.6529E-01 |
| 6 | -50.705 | -5.0669E-02 | -4.6051E-02 | 2.0741E-01 | -4.0841E-01 | 4.3669E-01 |
| 7 | -7.2612 | -2.2125E-01 | 1.2355E-01 | -4.0046E-01 | 4.1312E-01 | -3.4437E-01 |
| 8 | 4.0417 | -7.8337E-02 | 7.5E-02 | -3.4062E-02 | 1.5471E-02 | -2.8597E-03 |
| 9 | -36.141 | -2.2157E-01 | 1.3687E-01 | -3.6937E-02 | 4.9224E-03 | -2.6314E-04 |
| 10 | -40.876 | -9.8465E-02 | 3.3099E-02 | -7.3378E-03 | 8.1625E-04 | -3.2649E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.445 | mm | 0.02667 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls this an infrared lens for a single wavelength but does not name the wavelength.
  The table prints indices at the d line (1.544, 1.636), but the printed focal lengths of the single
  lenses and of the whole lens do not fit these. Over all embodiments they ask for 1.5364 in place
  of 1.544, 1.6162 in place of 1.636. The plastics with these numbers have about such indices near
  0.94 µm. The lens is written with these calculated indices; the index of the filter plate is the
  printed one.
- The table was read by an AI from the text of the patent and traced before it was taken.
