# Reproduction lens, 5 elements, 84.431 mm, f/5.06

- lens: US6909559B2/embodiment-6
- source: US6909559B2
- example: Embodiment 6, in text.md
- type: reproduction lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 84.431
- f_number: 5.06
- half_field_deg: 19
- magnification: -0.23622
- wavelength_um: 0.5461
- reading: program

## Description

A reproduction lens by Ricoh Company, Ltd. from the patent "Lens for reading an original, method and
apparatus for reading an original, and image forming apparatus". It has 5 elements and one aspheric
surface. The focal length is 84.431 mm at f/5.06, with a half field of 19 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the column "ne" of the patent. The Abbe number is that
  of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400.86 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus of
  the object at this distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.681 | 5.005 | 1.81037 / 39.85 | element 1 |
| 2 | 55.578 | 0.479 | air |  |
| 3 | 24.784 | 7.269 | 1.77149 / 44.28 | element 2 |
| 4 | 366.816 | 1.5 | 1.64547 / 31.64 | element 3 |
| 5 | 13.947 | 9.985 | air |  |
| 6 | infinity | 4.445 | air | stop |
| 7 | -34.57 | 4.505 | 1.69416 / 31.16 | element 4 |
| 8 | -78.859 | 7.608 | air | asphere |
| 9 | -172.041 | 10 | 1.48866 / 70.4 | element 5 |
| 10 | -22.788 | 77.147434 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -5.09883 | 8.00906E-06 | 1.09569E-08 | -8.25047E-11 | 3.2534E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 84.431 | mm | 0.338 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnification, -0.23622, and no object distance. The object distance was
  calculated from it.
