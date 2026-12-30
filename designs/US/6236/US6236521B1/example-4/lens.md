# Digital still camera lens, 5 elements, 0.97147 to 1 mm, f/2.5

- lens: US6236521B1/example-4
- source: US6236521B1
- example: Numerical Example 4 and 10 in text.md
- type: digital still camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.97147 to 1
- f_number: 2.5
- half_field_deg: 38.65
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a digital still camera by Canon Kabushiki Kaisha, almost telecentric on the side of the
sensor. It has 5 elements and slides partly together when the camera is not in use.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | magnification | object distance | F-number | half field (deg) | d2 | d12 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | not given | infinity | 2.5 | 38.65 | 1.3 | 0.2247235 |
| 2 | 0.97147 | -0.047 | 19.59 | not given | not given | 1.41 | 0.226565 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.506 | 0.18 | 1.772499 / 49.6 | element 1 |
| 2 | 0.975 | d2 | air |  |
| 3 | 1.059 | 0.45 | 1.6779 / 54.9 | element 2, asphere |
| 4 | -2.511 | 0.2 | air |  |
| 5 | infinity | 0.55 | air | stop |
| 6 | -0.574 | 0.18 | 1.84666 / 23.8 | element 3 |
| 7 | 6.627 | 0.65 | 1.696797 / 55.5 | element 4 |
| 8 | -1.025 | 0.05 | air |  |
| 9 | 1.928 | 0.5 | 1.6779 / 54.9 | element 5 |
| 10 | -2.424 | 0.13 | air | asphere |
| 11 | infinity | 0.85 | 1.51633 / 64.2 | cover glass and filter of the sensor |
| 12 | infinity | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -3.74809E-02 | -2.99963E-01 | 0 | 0 |
| 10 | 0 | 1.40788E-01 | -3.66529E-02 | 1.89036E-02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.005 | printed | Numerical Example 4 and 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are printed for a focal length of 1.
- Position 2 is the near setting (magnification -0.047). The patent prints the magnification, not
  the distance; with the object distance that gives it, the picture lies at the same place as for a
  far object. In the folded state of the camera d2 is 0.25 mm.
- The patent prints the total length from surface 1 to the image, for a far object: 5.257 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
