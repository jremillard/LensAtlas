# Camera lens, 4 elements, 14.99 mm, f/8

- lens: US5502597A/embodiment
- source: US5502597A
- example: Table 1 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.99
- f_number: 8
- half_field_deg: 51.1
- wavelength_um: 0.5876
- reading: AI

## Description

A super-wide lens for a panorama camera by Eastman Kodak, from the patent "Wide-angle photographic
lens system and a photographic camera". The front part is a ball: a small ball lens cemented between
two shells of glass. Behind it stands one plastic meniscus with an aspheric face. The film is bent
around the lens and takes in more than 100 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 51.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -94.257 | 0.8 | 1.58267 / 46.5 | element 1 |
| 2 | 2.6257 | 1.775 | 1.788 / 47.4 | element 2 |
| 3 | -2.6257 | 0.8 | 1.8044 / 39.6 | element 3 |
| 4 | 94.257 | 0.767 | air |  |
| 5 | -7.0173025629 | 0.811 | 1.492 / 57.4 | element 4, asphere |
| 6 | -6.2213 | 12.85 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 5 | 0 | -1.23598E-02 | 9.33005E-03 | -5.54E-03 | 1.713324E-03 | -2.72971E-04 | 1.682503E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.99 | mm | 0.06 | printed | Table 1 in text.md |
| bf | paraxial focus from the last surface |  | 12.85 | mm | 0.06 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the stop stands in front of the triplet; its distance is not printed.
- The indices of the elements 1 and 3 are printed 1.583 and 1.805, with the Abbe numbers 46.5 and
  39.6. The glasses with these numbers have 1.58267 and 1.80440. With them the focal length is 15.04
  mm, with the printed ones 15.11 mm.
- The film is bent to a cylinder with the curvature -0.0172747 (radius 57.9 mm) and the aspheric
  terms k = 7.01687 and D = 0.2331943e-4.
- The table was read by an AI from the text of the patent and traced before it was taken.
