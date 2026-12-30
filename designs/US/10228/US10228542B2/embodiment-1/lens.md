# Infrared lens, 4 elements, 4.437 mm, f/2.4

- lens: US10228542B2/embodiment-1
- source: US10228542B2
- example: Embodiment 1, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.437
- f_number: 2.4
- half_field_deg: 34.5
- wavelength_um: 0.94
- reading: AI

## Description

An infrared lens by Newmax Technology from the patent "Four-piece infrared single wavelength lens
system". It has 4 elements with 8 aspheric surfaces. The focal length is 4.437 mm at f/2.4, with a
half field of 34.5 degrees.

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
- Half field: 34.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 1.311 | 0.728 | 1.5364 / 56.000 | asphere |
| 3 | 2.361 | 0.23 | air | asphere |
| 4 | infinity | 0.02 | air | stop |
| 5 | 3.989 | 0.351 | 1.6162 / 23.970 | asphere |
| 6 | 4.911 | 0.429 | air | asphere |
| 7 | -2.304 | 0.477 | 1.6162 / 23.970 | asphere |
| 8 | -1.737 | 0.663 | air | asphere |
| 9 | -3.525 | 0.596 | 1.5364 / 56.000 | asphere |
| 10 | 6.977 | 0.895 | air | asphere |
| 11 | infinity | 0.21 | 1.51 / 64.167 | plane plate |
| 12 | infinity | 0.075 | air |  |

Materials are index / Abbe number: the index near 0.94 µm (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.15275 | -1.0141E-02 | 2.8477E-03 | 4.1395E-03 | -2.9832E-02 | 2.6228E-02 | 0 |
| 3 | -5.2423 | 5.5191E-02 | -2.1654E-02 | -1.0322E-02 | 7.8199E-02 | 1.5643E-02 | 0 |
| 5 | -36.456 | -3.1672E-03 | -1.8133E-02 | -2.103E-01 | 3.2802E-01 | -3.603E-02 | 0 |
| 6 | 1.4391 | -1.5782E-02 | -1.0686E-01 | 2.9937E-01 | -5.0325E-01 | 4.3308E-01 | 0 |
| 7 | -33.566 | -3.2793E-01 | 5.4027E-01 | -8.52E-01 | 8.0629E-01 | -4.1792E-01 | -5.428E-03 |
| 8 | -0.80934 | 4.3562E-02 | -7.9936E-02 | 2.1179E-01 | -1.7691E-01 | 6.3594E-02 | -9.9235E-03 |
| 9 | -1.0649 | -9.1622E-02 | 5.7737E-02 | -1.0913E-02 | 4.9966E-04 | 3.3172E-05 | 0 |
| 10 | 2.6389 | -1.0074E-01 | 3.6252E-02 | -1.0129E-02 | 1.4882E-03 | -8.5898E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.437 | mm | 0.02662 | printed | lens table in text.md |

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
