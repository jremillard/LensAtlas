# Small camera lens with one gradient-glass lens, embodiment 5

- lens: US5973850A/embodiment-5
- source: US5973850A
- example: Embodiment 5
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.39
- f_number: 2.8
- half_field_deg: 38.8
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
- Half field: 38.8 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.3059 | 1 | 1.84666/23.78 |  |
| 2 | 18.6365 | 0.1 | air |  |
| 3 | 6.1423 | 0.7 | 1.72916/54.68 |  |
| 4 | 1.4183 | 1.5721 | air |  |
| 5 | infinity | 0.5021 | air | stop |
| 6 | infinity | 4.1834 | gradient 1 |  |
| 7 | -2.8211 | 2.0376 | air |  |
| 8 | infinity | 0.75 | 1.48749/70.21 |  |
| 9 | infinity | 1.1933 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.7 | -2.0804E-02 | 1.5598E-03 | 2.7535E-04 |
| 1 | 0.4861 | 1.71089 | -2.0229E-02 | 1.5598E-03 | 2.7535E-04 |
| 1 | 0.6563 | 1.69533 | -2.105E-02 | 1.5598E-03 | 2.7535E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.39 | mm | 0.00956 | printed | heading of embodiment 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is for an object at infinity. For an object at 50 mm the patent prints a space of
  1.921 instead of 1.5721 behind surface 4, which keeps the image in place.
- The table was read by an AI from the text of the patent and traced before it was taken.
