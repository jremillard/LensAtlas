# Small camera lens with one gradient-glass lens, embodiment 29

- lens: US5973850A/embodiment-29
- source: US5973850A
- example: Embodiment 29
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.67
- f_number: 2.8
- half_field_deg: 28.6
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
- Half field: 28.6 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.35 | air | stop |
| 2 | -1.6203 | 1 | 1.60311/60.68 |  |
| 3 | -2.5622 | 0.1 | air |  |
| 4 | 17.5919 | 5.7571 | gradient 1 |  |
| 5 | -4.7537 | 0.1 | air |  |
| 6 | 11.3407 | 2.0606 | 1.80610/40.95 |  |
| 7 | 7.3687 | 0.8 | air |  |
| 8 | infinity | 0.75 | 1.48749/70.21 |  |
| 9 | infinity | 1.1887 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.68 | -1.0518E-02 | 2.1212E-04 | 1.6881E-05 |
| 1 | 0.4861 | 1.6919 | -1.0225E-02 | 2.1212E-04 | 1.6881E-05 |
| 1 | 0.6563 | 1.6749 | -1.0643E-02 | 2.1212E-04 | 1.6881E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.67 | mm | 0.0147 | printed | heading of embodiment 29 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
