# Objective for two kinds of optical discs, with grating plate, CD, 3.08 mm, NA 0.5

- lens: US6760295B1/example-3-cd
- source: US6760295B1
- example: Example 3 with the thick cover layer in text.md
- type: optical disc objective
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.08
- f_number: 1
- half_field_deg: 1.1
- wavelength_um: 0.78
- reading: AI

## Description

An objective by Asahi (Pentax) from the patent "Optical pick-up" that reads DVD and CD. A plate with
a circular grating corrects the spherical aberration that comes from the different cover layers.
Here with the thick cover layer (1.2 mm) at 780 nm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those of the working wavelength; the Abbe number is printed for the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C4 r⁴ + C6 r⁶ + C8 r⁸ in mm at the design
  wavelength of 780 nm, first order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | 1.53677 / 55.6 | element 1 |
| 2 | infinity | 0.2 | air | diffractive, asphere |
| 3 | 1.954 | 2.287 | 1.53677 / 55.6 | element 2, asphere |
| 4 | -6.293 | 1.056 | air | asphere |
| 5 | infinity | 1.2 | 1.5733 | cover layer of the disc |
| 6 | infinity | -0.0004052306 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 3.2E-03 | 2.3E-04 | 3.8E-05 | 0 | 0 |
| 3 | -0.443 | -8.8E-04 | -1.51E-04 | -8.5E-05 | 3E-07 | -8.02E-06 |
| 4 | 0 | 2.69E-02 | -9.344E-03 | 1.405E-03 | -5.7E-05 | 0 |

Diffractive terms, in mm of light path at 0.78 µm:

| surface | C4 | C6 | C8 |
|---|---|---|---|
| 2 | -0.002053428 | -0.0001475526 | -2.439762E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.08 | mm | 0.0123 | printed | Example 3 in text.md |
| image_distance | distance of the paraxial focus behind the cover layer, surface 6 |  | 0 | mm | 0.007 | printed | surface 6 of Table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The grating works in the first order for both discs. Surface 2 carries its light path; the printed
  function is in wavelengths, here it is in mm for 780 nm.
- The indices of the lenses are those printed for 780 nm; the patent prints no index for the cover
  layer. Here it is 1.5733, polycarbonate.
- The table heads its index column n785, but the wavelength of this example is 780 nm.
- Misprint corrected: the distance d2 from surface 4 to the disc is 1.056, the patent text has
  1.500, the number of example 2. With 1.056 the light meets on the back of the cover layer, sharp
  to 0.0001 mm over the whole aperture, as in all other cases of this patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
