# Small camera lens with one gradient-glass lens, embodiment 10

- lens: US5973850A/embodiment-10
- source: US5973850A
- example: Embodiment 10
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.07
- f_number: 2.8
- half_field_deg: 32.5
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
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.5 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.2073 | 0.6 | 1.59551/39.21 |  |
| 2 | 1.8362 | 0.3513 | air |  |
| 3 | 2.943 | 0.7 | 1.88300/40.78 |  |
| 4 | -3.418 | 0.5383 | air |  |
| 5 | infinity | 0.6832 | air | stop |
| 6 | -2.5795 | 5.0077 | gradient 1 |  |
| 7 | -8.1779 | 0.1 | air |  |
| 8 | 8.857 | 0.8 | 1.69680/55.53 |  |
| 9 | infinity | 0.75 | 1.48749/70.21 |  |
| 10 | infinity | 1.1867 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.65 | -2.7276E-02 | 4.8438E-04 | 1.9531E-04 |
| 1 | 0.4861 | 1.66011 | -2.7183E-02 | 4.8438E-04 | 1.9531E-04 |
| 1 | 0.6563 | 1.64567 | -2.7317E-02 | 4.8438E-04 | 1.9531E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.07 | mm | 0.0123 | printed | heading of embodiment 10 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is for an object at infinity. For an object at 50 mm the patent prints a space of
  0.4332 instead of 0.3513 behind surface 2, which keeps the image in place.
- The table was read by an AI from the text of the patent and traced before it was taken.
