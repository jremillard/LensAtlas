# Infrared lens, 4 elements, 4.491 mm, f/2.4

- lens: US10228542B2/embodiment-3
- source: US10228542B2
- example: Embodiment 3, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.491
- f_number: 2.4
- half_field_deg: 34
- wavelength_um: 0.94
- reading: AI

## Description

An infrared lens by Newmax Technology from the patent "Four-piece infrared single wavelength lens
system". It has 4 elements with 8 aspheric surfaces. The focal length is 4.491 mm at f/2.4, with a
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
| 2 | 1.372 | 0.843 | 1.5364 / 56.000 | asphere |
| 3 | 2.606 | 0.162 | air | asphere |
| 4 | infinity | 0.105 | air | stop |
| 5 | 4.095 | 0.35 | 1.6162 / 23.970 | asphere |
| 6 | 4.839 | 0.433 | air | asphere |
| 7 | -2.66 | 0.389 | 1.6162 / 23.970 | asphere |
| 8 | -1.938 | 0.573 | air | asphere |
| 9 | -4.383 | 0.663 | 1.6162 / 23.970 | asphere |
| 10 | 6.96 | 0.895 | air | asphere |
| 11 | infinity | 0.21 | 1.51 / 64.167 | plane plate |
| 12 | infinity | 0.075 | air |  |

Materials are index / Abbe number: the index near 0.94 µm (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0.08116 | -8.6497E-03 | -6.0209E-03 | 9.8734E-03 | -1.6709E-02 | 8.0128E-03 |
| 3 | -7.4271 | 3.9108E-02 | -4.4722E-02 | 4.557E-03 | 7.0047E-02 | -4.7047E-02 |
| 5 | -49.678 | -2.1013E-02 | -4.1191E-02 | -2.0905E-01 | 3.9413E-01 | -1.1814E-01 |
| 6 | -11.307 | -3.6265E-02 | -1.327E-01 | 2.9832E-01 | -4.8983E-01 | 4.0681E-01 |
| 7 | -54.696 | -3.4334E-01 | 5.2882E-01 | -8.7206E-01 | 7.6893E-01 | -3.9038E-01 |
| 8 | -0.37927 | 8.2219E-03 | 4.8017E-03 | 6.0831E-02 | -3.9802E-02 | 4.7576E-03 |
| 9 | -0.053525 | -1.1857E-01 | 7.7436E-02 | -1.8065E-02 | 1.78E-03 | -5.2416E-05 |
| 10 | -1.5617 | -1.0495E-01 | 3.8599E-02 | -1.041E-02 | 1.4348E-03 | -7.4041E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.491 | mm | 0.02695 | printed | lens table in text.md |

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
