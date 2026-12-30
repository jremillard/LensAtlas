# Small camera lens with one gradient-glass lens, embodiment 2

- lens: US5973850A/embodiment-2
- source: US5973850A
- example: Embodiment 2
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.86
- f_number: 2.8
- half_field_deg: 34.25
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
- Stop: 0.3648 behind surface 5, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.25 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.7537 | 0.8 | 1.84666/23.78 |  |
| 2 | 26.034 | 0.1 | air |  |
| 3 | 1.8606 | 0.7795 | 1.76182/26.52 |  |
| 4 | 0.9682 | 0.5595 | air |  |
| 5 | -4.2257 | 4.1244 | gradient 1 |  |
| 6 | -2.782 | 0.1 | air |  |
| 7 | 5.4979 | 0.9 | 1.61800/63.39 |  |
| 8 | -10.1657 | 0.7424 | air |  |
| 9 | infinity | 0.75 | 1.48749/70.21 |  |
| 10 | infinity | 1.19 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.65 | -1.5265E-02 | 2.0401E-04 | 1.392E-04 |
| 1 | 0.4861 | 1.66011 | -1.515E-02 | 2.0401E-04 | 1.392E-04 |
| 1 | 0.6563 | 1.64567 | -1.5314E-02 | 2.0401E-04 | 1.392E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.86 | mm | 0.0114 | printed | heading of embodiment 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is for an object at infinity. For an object at 50 mm the patent prints a space of
  0.9039 instead of 0.1 behind surface 2. The image then lies 0.09 mm too far back. For an object at
  100 mm it stays in place, so one of the two numbers is probably a misprint.
- Stop: the text puts the aperture stop inside the gradient lens, 0.3648 mm behind its front
  surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
