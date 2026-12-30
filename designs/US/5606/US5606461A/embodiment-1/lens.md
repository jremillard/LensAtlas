# Camera lens, 3 elements, 100 mm, f/4.1

- lens: US5606461A/embodiment-1
- source: US5606461A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4.1
- half_field_deg: 34.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Behind stop triplet lens". It has 3 elements and
one aspheric surface. The focal length is 100 mm at f/4.1, with a half field of 34.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.304 | 10.8104 | 1.7725 / 49.68 | element 1 |
| 2 | 68.1714 | 3.0887 | air |  |
| 3 | -108.4094 | 3.4748 | 1.584 / 31 | element 2, asphere |
| 4 | 25.5088 | 4.247 | air |  |
| 5 | 49.5272 | 6.9496 | 1.5357 / 40.58 | element 3 |
| 6 | -56.8243 | 3.4748 | air |  |
| 7 | infinity | 74.867 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A8 |
|---|---|---|
| 3 | 8.723 | 8.101E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface with power |  | 78.342 | mm | 0.313 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Look again: with the numbers of this file the picture is not sharp, also on the axis. A number in
  the patent is probably misprinted. No single change is proven, so nothing was changed. The other
  sign of the conic number would make it sharper.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Asphere: the examples 9 to 12 print a negative k for this surface, this one a positive k. The sign
  may be a misprint.
