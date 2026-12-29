# Eyepiece, 4 elements, 21.81 mm, f/3.63

- lens: US5986816A/embodiment-1
- source: US5986816A
- example: Embodiment 1 in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21.81
- f_number: 3.63
- half_field_deg: 28
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Mitsubishi Denki Kabushiki Kaisha from the patent "Eyepiece optical system and
eyepiece image display device". It has 4 elements and 6 aspheric surfaces. The focal length is 21.81
mm at f/3.63, with a half field of 28 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -45.04546 | 3.316455 | 1.816 / 46.6 | element 1 |
| 2 | -22.75357 | 0.25 | air |  |
| 3 | -133.9276 | 4.01756 | 1.8348 / 42.7 | element 2, asphere |
| 4 | -26.32556 | 0.25 | air | asphere |
| 5 | 93.36159 | 9.329371 | 1.8155 / 44.3 | element 3, asphere |
| 6 | -6.144569 | 0.2018781 | air | asphere |
| 7 | -80.05402 | 3.674136 | 1.9525 / 20.4 | element 4, asphere |
| 8 | 4.31012 | 9.1936 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -45.9858 | 7.043159E-05 | -1.025554E-06 | 2.338535E-09 | -1.744236E-12 |
| 4 | -45.33062 | -7.586274E-05 | 1.134576E-07 | -1.768406E-09 | 3.166384E-12 |
| 5 | -339.5848 | -1.030614E-05 | 9.367678E-09 | 4.62516E-11 | -8.498515E-15 |
| 6 | -7.568682 | -5.466875E-06 | -1.858385E-08 | -3.665305E-11 | 2.194468E-13 |
| 7 | 1.002814 | 3.82159E-06 | 4.282619E-08 | -4.547165E-11 | 4.919197E-14 |
| 8 | -7.516429 | 9.578363E-06 | 5.980394E-08 | -1.755436E-10 | -2.087746E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.81 | mm | 0.0872 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05986816-1.zmx` from the page [eyepieces](https://www.lens-designs.com/eyepieces) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- **Doubtful values:** the table gives other values than these: `f` (calculated 21.6532). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
- The patent also lists the eye point, a stop 10.5 in front of surface 1 with a diameter of 6 mm.
