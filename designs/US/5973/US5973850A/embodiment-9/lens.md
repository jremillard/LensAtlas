# Small camera lens with one gradient-glass lens, embodiment 9

- lens: US5973850A/embodiment-9
- source: US5973850A
- example: Embodiment 9
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.02
- f_number: 2.8
- half_field_deg: 30.5
- wavelength_um: 0.5876
- reading: AI

## Description

A small lens for a video or phone camera. One of its lenses has a gradient: its index falls from the
axis to the edge and does part of the focusing. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: 1.2232 behind surface 5, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.5 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.2701 | 0.8 | 1.78470/26.22 |  |
| 2 | 9.9483 | 0.05 | air |  |
| 3 | 2.5823 | 0.6 | 1.72600/53.57 |  |
| 4 | 1.4322 | 0.7 | air |  |
| 5 | -22.013 | 5.4365 | gradient 1 |  |
| 6 | -2.3784 | 0.12 | 1.51742/52.42 |  |
| 7 | -2.3784 | 0.4964 | air | asphere |
| 8 | infinity | 0.75 | 1.48749/70.21 |  |
| 9 | infinity | 1.1894 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 2.4484E-02 | -5.5068E-03 | 2.1303E-03 | -2.4346E-04 |

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.76 | -1.7605E-02 | -5.0256E-05 |
| 1 | 0.4861 | 1.77023 | -1.7606E-02 | -5.0256E-05 |
| 1 | 0.6563 | 1.75562 | -1.7605E-02 | -5.0256E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.02 | mm | 0.0121 | printed | heading of embodiment 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is for an object at infinity. For an object at 50 mm the patent prints a space of
  0.6684 instead of 0.4964 behind surface 7, which keeps the image in place.
- Stop: the text puts the aperture stop inside the gradient lens, 1.2232 mm behind its front
  surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
