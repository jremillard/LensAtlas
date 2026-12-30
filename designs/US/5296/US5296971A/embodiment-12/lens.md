# Endoscope objective, 4 elements, 1 mm, f/2.511

- lens: US5296971A/embodiment-12
- source: US5296971A
- example: Embodiment 12 in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.511
- half_field_deg: 57
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 4 elements and 1 aspheric surface. The focal length is 1 mm at f/2.511, with a
half field of 57 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3375 | 1.883 / 40.78 | element 1 |
| 2 | 0.9209 | 0.7167 | air |  |
| 3 | 2.2429 | 1.4831 | 1.72 / 50.25 | element 2 |
| 4 | -1.9662 | 0.088 | air |  |
| 5 | infinity | 0.3552 | 1.52287 / 59.89 | stop |
| 6 | infinity | 0.0266 | air |  |
| 7 | infinity | 0.5506 | 1.52 / 74 |  |
| 8 | infinity | 0.0877 | air |  |
| 9 | 2.3798 | 0.8765 | 1.6968 / 55.52 | element 3 |
| 10 | -1.033 | 0.194 | 1.84666 / 23.78 | element 4 |
| 11 | -3.1602 | 0.0888 | air | asphere |
| 12 | infinity | 0.3552 | 1.52287 / 59.89 |  |
| 13 | infinity | 0.4498 | air |  |
| 14 | infinity | 0.8881 | 1.51633 / 64.15 |  |
| 15 | infinity | -0.08640538 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 7.5385E-02 | -1.0527E-01 | 6.2616E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text of the patent prints A6 of surface 11 as +0.10527. The minus sign is lost: with it a fan
  of rays at the printed F-number meets within 0.014 at the edge of the field (0.26 as printed), and
  the image height at 57 degrees is 0.887 for an object at infinity (0.947 as printed). The patent
  prints IH = 0.9111, 2.7 percent more, because an endoscope works close to the object; in
  embodiments 4, 7, 8 and 11 it is 2.3 to 3.5 percent more in the same way.
- The patent uses a formula in which a sphere has P = 1. The conic constant K of this table is that
  number minus 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
