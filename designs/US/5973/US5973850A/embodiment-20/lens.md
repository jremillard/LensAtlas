# Small camera lens with one gradient-glass lens, embodiment 20

- lens: US5973850A/embodiment-20
- source: US5973850A
- example: Embodiment 20
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.38
- f_number: 2.8
- half_field_deg: 30.2
- wavelength_um: 0.5876
- reading: AI

## Description

A small lens for a video or phone camera. One of its lenses has a gradient: its index falls from the
axis to the edge and does part of the focusing. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.2 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | 36.0547 | 0.6 | 1.88300/40.78 |  |
| 3 | -6.9767 | 0.7937 | air |  |
| 4 | -1.6638 | 2.7522 | gradient 1 |  |
| 5 | -2.5548 | 0.05 | air |  |
| 6 | 4.7748 | 2.1 | 1.77250/49.60 |  |
| 7 | -2.971 | 0.5 | 1.80518/25.43 |  |
| 8 | 7.8073 | 0.3 | air |  |
| 9 | infinity | 0.75 | 1.48749/70.21 |  |
| 10 | infinity | 1.1909 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.66 | -1.5683E-02 | 1.9657E-04 | 3.407E-04 |
| 1 | 0.4861 | 1.67216 | -1.5647E-02 | 1.9657E-04 | 3.407E-04 |
| 1 | 0.6563 | 1.65479 | -1.5699E-02 | 1.9657E-04 | 3.407E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.38 | mm | 0.0135 | printed | heading of embodiment 20 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed 1/V1 = -3.33 x 10^-2 does not follow from the values of the three lines, which give a
  tenth of it. The values are kept as printed.
- The table is for an object at infinity. For an object at 50 mm the patent prints a space of
  0.5322 instead of 0.3 behind surface 8, which keeps the image in place.
- The table was read by an AI from the text of the patent and traced before it was taken.
