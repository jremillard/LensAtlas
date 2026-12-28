# Miniature camera lens, 4 elements, 3.64 mm, f/2.94

- lens: US7633690B2/embodiment-1
- source: US7633690B2
- example: Embodiment 1 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.64
- f_number: 2.94
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Techwin Co., Ltd. from the patent "Photographic lens". It has 4
elements and 8 aspheric surfaces. The focal length is 3.64 mm at f/2.94, with a half field of 32
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.1736 | 0.45 | 1.68976 / 52.7 | element 1, stop, asphere |
| 2 | 2.7574 | 0.372 | air | asphere |
| 3 | -1.8155 | 0.4 | 1.632 / 23.4 | element 2, asphere |
| 4 | -4.2562 | 0.359 | air | asphere |
| 5 | -4.7608 | 0.573 | 1.53318 / 57 | element 3, asphere |
| 6 | -0.9945 | 0.426 | air | asphere |
| 7 | -0.7556 | 0.61 | 1.53318 / 57 | element 4, asphere |
| 8 | -2.1256 | 0.4 | air | asphere |
| 9 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 10 | infinity | 0.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.814857 | 9.33546E-02 | 1.56291E-01 | -2.70276E-01 | 4.91412E-01 |
| 2 | -1.020496 | 3.60552E-02 | 0 | 0 | 0 |
| 3 | 5.618813 | 3.74498E-02 | -2.45422E-01 | 8.80929E-01 | -3.46733E-01 |
| 4 | 0 | 4.82883E-02 | -3.66867E-02 | -1.03528E-03 | 3.74112E-01 |
| 5 | 0 | -7.99988E-02 | 1.62944E-01 | -2.31694E-01 | 1.05829E-01 |
| 6 | -4.000614 | -2.54496E-01 | 4.51907E-01 | -2.32175E-01 | 3.44666E-02 |
| 7 | -1.766567 | 2.44689E-01 | -8.79476E-02 | 1.72483E-02 | -1.80884E-03 |
| 8 | 0 | 1.35029E-01 | -6.18082E-02 | 1.35973E-02 | -1.03097E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.64 | mm | 0.0146 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 0.31 | mm | 0.006 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07633690-1.ZMX` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- **Doubtful values:** the table gives other values than these: `bf` (calculated 0.318788). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
