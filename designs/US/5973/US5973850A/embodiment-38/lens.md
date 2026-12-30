# Small camera lens with one gradient-glass lens, embodiment 38

- lens: US5973850A/embodiment-38
- source: US5973850A
- example: Embodiment 38
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.48
- f_number: 2.8
- half_field_deg: 28.85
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
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.85 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.6 | 1.88300/40.78 |  |
| 2 | -7.3094 | 0.05 | air |  |
| 3 | infinity | 1.203 | air | stop |
| 4 | -1.5102 | 2.6779 | gradient 1 |  |
| 5 | -2.4601 | 0.05 | air |  |
| 6 | 4.3486 | 2.3 | 1.73400/51.49 |  |
| 7 | -2.9908 | 0.5 | 1.78470/26.22 |  |
| 8 | 7.9176 | 0.4 | air |  |
| 9 | infinity | 0.75 | 1.48749/70.21 |  |
| 10 | infinity | 1.1833 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.66 | -1.7096E-02 | 5.9455E-05 | 3.4671E-04 |
| 1 | 0.4861 | 1.67216 | -1.7056E-02 | 5.9455E-05 | 3.4671E-04 |
| 1 | 0.6563 | 1.65479 | -1.7113E-02 | 5.9455E-05 | 3.4671E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.48 | mm | 0.0139 | printed | heading of embodiment 38 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints N60 of the F line as 0.00034571. The other lines, which all have the same value,
  asks for 0.00034671, so this is taken for a misprint and corrected here.
- The table is for an object at infinity. For an object at 200 mm the patent prints a space of
  0.4068 instead of 0.05 behind surface 2, which keeps the image in place.
- The table was read by an AI from the text of the patent and traced before it was taken.
