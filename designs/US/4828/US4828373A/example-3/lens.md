# Single lens for optical discs, 4.77 mm, NA 0.5

- lens: US4828373A/example-3
- source: US4828373A
- example: Example 3, in text.md
- type: optical disc lens
- elements: 1
- surfaces: sphere, even asphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 4.77351
- numerical_aperture: 0.5
- wavelength_um: 0.8
- reading: AI

## Description

A lens of one element for reading optical discs, by Canon. Only the front is aspheric, with even and
odd powers.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 4.774.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3 | 2.84637 | 1.4855 | asphere |
| 2 | -7.02852 | 2.5528 | air |  |
| 3 | infinity | 1.1 | 1.4855 | cover layer of the disc |

Materials are given by their refractive index.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 6.30196E-04 | -4.93745E-03 | 2.44753E-05 | -2.48547E-04 | -1.64517E-05 | -2.26207E-05 | 1.46862E-06 | -5.57363E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.77351 | mm | 0.0191 | printed | Example 3, in text.md |
| bf | paraxial image behind the last surface |  | 1.1 | mm | 0.005 | printed | text.md: disk thickness |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the working distance is printed 2.355280. With 2.55280 the image lies in the disc at the
  printed 1.1 mm to a thousandth of a mm.
- The formula of the surface is only a picture. The terms A1', B1, B1' ... E1 are taken as the
  powers 3, 4, 5 ... 10, as the text says that it goes to the tenth power. The ray trace proves it.
- Examples 1 and 2 are pictures in the text and were not read.
- Ray trace: the light on the axis comes together with a path difference of 0.10 wavelengths up to a
  numerical aperture of 0.5, so the whole table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
