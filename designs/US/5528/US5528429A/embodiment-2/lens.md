# Zoom lens, 6 elements, 39.3 to 116.4 mm, f/3.62 to 9.78

- lens: US5528429A/embodiment-2
- source: US5528429A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 116.4
- f_number: 3.62 to 9.78
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camara Kabushiki Kaisha from the patent "High-magnification zoom lens
system". It has 6 elements and 4 aspheric surfaces. The focal length is 39.3 to 116.4 mm at f/3.62
to 9.78. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 39.3 | 3.62 | 1.5 | 13.26 | 8.949786 |
| 2 | 55 | 4.89 | 6.178 | 8.583 | 20.73066 |
| 3 | 116.4 | 9.78 | 12.686 | 2.074 | 65.9727 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.326 | 1.5 | 1.834 / 37.05 | element 1 |
| 2 | -30.899 | 1 | air |  |
| 3 | 1052.587 | 2 | 1.5168 / 64.2 | element 2 |
| 4 | -20.348 | d4 | air |  |
| 5 | 19.265 | 2.5 | 1.84666 / 23.82 | element 3, asphere |
| 6 | 16.277 | 4.705 | air | asphere |
| 7 | 209.666 | 4.9 | 1.5168 / 64.2 | element 4 |
| 8 | -16.618 | 2.2 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -40.629 | 2.5 | 1.5834 / 30.23 | element 5, asphere |
| 11 | -21.069 | 3.125 | air | asphere |
| 12 | -12.17 | 1 | 1.801 / 46.54 | element 6 |
| 13 | -112.448 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 0 | 0 | -9.7544E-05 | 0 | -1.0716E-06 | 0 | 1.0311E-09 | 0 | 6.6101E-11 | 0 | -1.5569E-12 | 0 | 0 | 0 | 0 |
| 6 | 0 | 0 | -8.9731E-05 | 0 | -1.7068E-06 | 0 | 2.3481E-08 | 0 | -2.1301E-10 | 0 | -1.6296E-12 | 0 | 6.5829E-16 | 0 | 5.8947E-17 |
| 10 | 0 | -4.8875E-04 | 2.4712E-04 | -4.155E-05 | 4.5239E-06 | 7.9939E-08 | -4.4781E-08 | -4.2511E-10 | 3.377E-10 | 7.9128E-12 | -2.0467E-12 | 6.0303E-16 | 6.4064E-16 | 1.0109E-16 | 1.1619E-17 |
| 11 | 0 | -4.6929E-04 | 1.3287E-04 | -1.2024E-05 | -2.6548E-07 | 4.0398E-08 | 4.1554E-08 | -6.7388E-09 | 1.191E-10 | 3.0611E-11 | -1.548E-12 | -1.5678E-15 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 116.4 | mm | 0.466 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f_1` (calculated 39.104). The
  other embodiments with the same long end, 55.0 and 116.4, print 39.1 here, so 39.3 is probably a
  misprint.
- The table was read by an AI from the text of the patent and traced before it was taken.
