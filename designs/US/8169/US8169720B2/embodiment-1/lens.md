# Wide-angle lens with rear focus, 5 elements, 14.24 mm, f/2.8

- lens: US8169720B2/embodiment-1
- source: US8169720B2
- example: Embodiment 1, table 1, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 14.24 to 14.01
- f_number: 2.8 to 2.9
- half_field_deg: 37.2 to 37
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens for cameras by Hoya (Pentax) from the patent "Rear focus wide-angle lens system
and electronic imaging device using the same". It has 5 elements. For close focus the lenses behind
the stop move forward.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d5 | d10 |
|---|---|---|---|---|---|---|
| 1 | 14.24 | infinity | 2.8 | 37.2 | 6.597 | 20.595 |
| 2 | 14.01 | 99.96 | 2.9 | 37 | 4.698 | 22.494 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.461 | 1.8 | 1.69350 / 53.3 | element 1, asphere |
| 2 | 10.312 | 13.93 | air | asphere |
| 3 | 28.238 | 4.95 | 1.88300 / 40.8 | element 2 |
| 4 | -100.246 | 7.368 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -14.73 | 1.5 | 1.71736 / 29.5 | element 3 |
| 7 | 32.457 | 3.65 | 1.72916 / 54.7 | element 4 |
| 8 | -32.457 | 0.1 | air |  |
| 9 | 29.375 | 5.3 | 1.49700 / 81.6 | element 5, asphere |
| 10 | -13.494 | d10 | air | asphere |
| 11 | infinity | 1.95 | 1.51680 / 64.2 | filter |
| 12 | infinity | 1.4 | air |  |
| 13 | infinity | 0.5 | 1.51680 / 64.2 | cover glass |
| 14 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.476E-05 | -2.036E-07 | 3.424E-10 | 4.97E-13 |
| 2 | -0.25 | -1.42E-05 | -4.501E-08 | -5.898E-09 | 0 |
| 9 | 0 | -6.116E-05 | 2.004E-07 | 1.078E-09 | -4.946E-12 |
| 10 | 0 | 6.755E-05 | 6.377E-09 | 2.166E-09 | 5.787E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.24 | mm | 0.057 | printed | lens table of Embodiment 1, table 1 in text.md |
| f_2 | focal length | position 2 | 14.01 | mm | 0.056 | printed | lens table of Embodiment 1, table 1 in text.md |
| m | magnification | position 2 | -0.129 |  | 0.002 | printed | table 1 of text.md |
| bf | paraxial focus from the last surface of the table | position 1 | 0.1 | mm | 0.03 | printed | table 1 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance of position 2 is calculated so that the printed magnification follows. It
  comes out as 100.0 mm; the patent prints 0.1 m.
- The space of surface 12 is printed as 0.800. With it the total length is 69.14 mm instead of the
  printed 69.74, and the image falls 0.60 mm behind its plane at both settings. With 1.400 both
  follow, so that is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
