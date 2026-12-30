# Zoom lens, 7 elements, 39.158 to 101.809 mm, f/4.6 to 9.2

- lens: US5576891A/embodiment-6
- source: US5576891A
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.158 to 101.809
- f_number: 4.6 to 9.2
- half_field_deg: 28.3 to 12
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens using a first lens group having a
positive focal length and a second lens group having a negative focal length". It has 7 elements and
1 aspheric surface. The focal length is 39.158 to 101.809 mm at f/4.6 to 9.2, with a half field of
28.3 to 12 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 39.158 | 4.6 | 28.3 | 16.37 | 7.224715 |
| 2 | 63.156 | not given | not given | 7.81 | 31.70685 |
| 3 | 101.809 | 9.2 | 12 | 2.5 | 71.22288 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.867 | 2.11 | 1.56732 / 42.84 | element 1 |
| 2 | 42.334 | 1.86 | air |  |
| 3 | -16.014 | 1.5 | 1.835 / 42.98 | element 2 |
| 4 | 16.154 | 0.1 | air |  |
| 5 | 15.971 | 4.48 | 1.58913 / 61.25 | element 3 |
| 6 | -18.21 | 0.82 | air |  |
| 7 | 71.346 | 3.2 | 1.58313 / 59.46 | element 4, asphere |
| 8 | -18.922 | 0.5 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -54.159 | 2.83 | 1.70154 / 41.15 | element 5 |
| 11 | -20.712 | 2.64 | air |  |
| 12 | -18.964 | 1.5 | 1.7433 / 49.22 | element 6 |
| 13 | -949.861 | 3.68 | air |  |
| 14 | -16.853 | 1.8 | 1.5168 / 64.2 | element 7 |
| 15 | -40.884 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 20.0771 | -2.23797E-05 | 3.20285E-07 | -1.12701E-08 | 8.99475E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.158 | mm | 0.157 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 63.156 | mm | 0.253 | printed | Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 101.809 | mm | 0.407 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms are printed for the sixth surface with K = -20.07710. Used here: the seventh
  surface with K = +20.0771. Embodiments 14 and 20 have the same kind of asphere (K = 19.4 and 10.3
  with A negative, B positive, C negative, D positive). Then the light on the axis is as sharp as in
  the other embodiments, within 0.8 mm along the axis at the longest focal length; as printed, or
  with K = -2.00771 on surface 6, it is up to 5 mm off or worse.
- The table was read by an AI from the text of the patent and traced before it was taken.
