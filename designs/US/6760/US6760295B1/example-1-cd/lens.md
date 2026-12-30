# Objective for two kinds of optical discs, with grating plate, CD, 3.52 mm, NA 0.45

- lens: US6760295B1/example-1-cd
- source: US6760295B1
- example: Example 1 with the thick cover layer in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.52
- f_number: 1.1111
- half_field_deg: 1
- wavelength_um: 0.785
- reading: AI

## Description

An objective by Asahi (Pentax) from the patent "Optical pick-up" that reads DVD and CD. A plate with
a circular grating corrects the spherical aberration that comes from the different cover layers.
Here with the thick cover layer (1.2 mm) at 785 nm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those of the working wavelength; the Abbe number is printed for the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C4 r⁴ + C6 r⁶ + C8 r⁸ in mm at the design
  wavelength of 785 nm, first order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.53665 / 55.6 | plate |
| 2 | infinity | 0.2 | air | diffractive |
| 3 | 2.084 | 2.4 | 1.53665 / 55.6 | element 1, asphere |
| 4 | -12.23 | 1.344 | air | asphere |
| 5 | infinity | 1.2 | 1.5733 | cover layer of the disc |
| 6 | infinity | 0.0001599896 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.44 | -1.24E-03 | -2.28E-04 | -8.6E-05 | 2.33E-05 | -6.39E-06 |
| 4 | 0 | 1.984E-02 | -5.8E-03 | 4.73E-04 | 1.02E-05 | 0 |

Diffractive terms, in mm of light path at 0.785 µm:

| surface | C4 | C6 | C8 |
|---|---|---|---|
| 2 | -0.0010362 | -0.00016799 | 1.97035E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.52 | mm | 0.0141 | printed | Example 1 in text.md |
| image_distance | distance of the paraxial focus behind the cover layer, surface 6 |  | 0 | mm | 0.007 | printed | surface 6 of Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The grating works in the first order for both discs. Surface 2 carries its light path; the printed
  function is in wavelengths, here it is in mm for 785 nm.
- The indices of the lenses are those printed for 785 nm; the patent prints no index for the cover
  layer. Here it is 1.5733, polycarbonate.
- The table was read by an AI from the text of the patent and traced before it was taken.
