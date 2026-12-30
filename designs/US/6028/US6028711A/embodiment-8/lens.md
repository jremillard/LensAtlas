# Scanner lens, 3 elements, 27.38 mm, f/6

- lens: US6028711A/embodiment-8
- source: US6028711A
- example: Tables 16 and 17 in text.md
- type: scanner lens
- elements: 3
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 27.38
- f_number: 6
- half_field_deg: 11.4
- magnification: -0.7559
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for reading documents in a color scanner by Asahi Kogaku Kogyo Kabushiki Kaisha: one glass
lens and two plastic lenses, with fine diffractive steps on a plastic face that take away the color
error. It images the page 0.7559 times as large on the line sensor, at f/6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ in mm at the d line (587.6 nm),
  first order, so in radians 2π φ / 0.0005876. At another wavelength λ the path is φ λ / 587.6 nm. A
  negative C2 focuses. The patent prints P2 and P4 in waves: C2 = 0.0005876 P2.

## System

- Object at a distance of 59.449 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object, with the diffractive surface included.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.414 | 3.7 | 1.492 / 58 | element 1 |
| 2 | 5.39 | 1.6 | air | asphere, diffractive |
| 3 | infinity | 2.35 | air | stop |
| 4 | -25.683 | 5.2 | 1.51633 / 64.1 | element 2 |
| 5 | -8.041 | 0 | air |  |
| 6 | 7.879 | 2.12 | 1.59 / 30 | element 3, asphere |
| 7 | 5.933 | 39.3207 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 4.65862E-04 | 2.77242E-05 | 0 |
| 6 | 0 | -9.20289E-04 | 4.5404E-06 | 0 |
| 7 | 0 | -1.59932E-03 | 7.09245E-06 | -3.88877E-07 |

| surface | C2 | C4 |
|---|---|---|
| 2 | -0.00199549 | -1.82156E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.38 | mm | 0.11 | printed | Tables 16 and 17 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radius 3 (surface 4) is printed as -28.683. It is taken as -25.683, which gives the printed focal
  length (26.26 mm with the printed number) and the two printed ratios of lens powers in Table 27.
- A4 of surface 6 is printed as -4.20289E-04. It is taken as -9.20289E-04: of all changes of one
  digit only this one brings the rays from the axis together (0.02 instead of 0.6 mm).
- The patent prints the magnification, not the distances. Object and image distance here are the
  ones that give it, without the two cover glasses.
- A cover glass of 5.00 mm lies in front of the lens (on the page) and one of 0.70 mm on the sensor.
  Their places and glass are not printed, so they are left out.
- The patent corrects the lens for 540 nm; its indices are for the d line. The traced focal length
  at the d line is 0.1 to 0.2 % shorter than printed for this reason.
- The table was read by an AI from the text of the patent and traced before it was taken.
