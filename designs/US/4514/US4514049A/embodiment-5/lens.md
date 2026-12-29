# Copying lens, 6 elements, 342.12 to 322.59 mm, f/11.2

- lens: US4514049A/embodiment-5
- source: US4514049A
- example: Embodiment 5, in text.md
- type: copying lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 342.12 to 322.59
- f_number: 11.2
- half_field_deg: 17.2 to 17.5
- wavelength_um: 0.5876
- reading: program
- magnification: 1 to 0.615

## Description

A copying lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens system for finite
conjugate distances". It has 6 elements with spherical surfaces only. The focal length is 342.12 to
322.59 mm at f/11.2, with a half field of 17.2 to 17.5 degrees, at a magnification of 1 to 0.615.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d4 | d6 | d7 | d9 | d13 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 342.12 | 11.2 | 17.2 | 638.446829 | 1 | 5.19 | 6.055 | 6.055 | 5.19 | 638.446829 |
| 2 | 338.91 | 11.2 | 19.4 | 704.474462 | 0.824 | 5.55 | 5.695 | 5.695 | 5.55 | 572.430746 |
| 3 | 322.59 | 11.2 | 17.5 | 801.518529 | 0.615 | 7.472 | 3.773 | 3.773 | 7.472 | 475.363202 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.764 | 18.821 | 1.65844 / 50.8 | element 1 |
| 2 | 124.102 | 9.556 | air |  |
| 3 | -154.438 | 4.227 | 1.61659 / 36.6 | element 2 |
| 4 | 168.128 | d4 | air |  |
| 5 | 3460 | 8.65 | 1.744 / 44.9 | element 3 |
| 6 | -116.975 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 116.975 | 8.65 | 1.744 / 44.9 | element 4 |
| 9 | -3460 | d9 | air |  |
| 10 | -168.128 | 4.227 | 1.61659 / 36.6 | element 5 |
| 11 | 154.438 | 9.556 | air |  |
| 12 | -124.102 | 18.821 | 1.65844 / 50.8 | element 6 |
| 13 | -92.764 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 342.12 | mm | 1.37 | printed | lens table of Embodiment 5 in text.md |
| m_1 | magnification, absolute value, object at the given distance | position 1 | 1 |  | 0.5 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 338.91 | mm | 1.36 | printed | lens table of Embodiment 5 in text.md |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 0.824 |  | 0.00824 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 322.59 | mm | 1.29 | printed | lens table of Embodiment 5 in text.md |
| m_3 | magnification, absolute value, object at the given distance | position 3 | 0.615 |  | 0.00615 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Aperture: the patent prints 11.2 as the effective F-number. For a copying lens this is normally
  the value on the image side at the given magnification. The patent does not define it.
- The object distances are calculated from the printed magnifications.
