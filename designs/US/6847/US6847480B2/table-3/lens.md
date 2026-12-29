# Single-lens microscope lens 1.67 mm with two aspheres, NA 0.35, centered design

- lens: US6847480B2/table-3
- source: US6847480B2
- example: Table 3, in text.md
- type: microscope objective
- elements: 1
- surfaces: sphere, even asphere
- materials: acrylic
- configurations: 1
- object: finite
- focal_length_mm: 1.6667
- wavelength_um: 0.55
- reading: AI

## Description

A tiny magnifying lens for a Leeuwenhoek microscope, that is a microscope with a single lens that is
held close to the eye, 150x. Molded in acrylic with two aspheric sides, it gives a far sharper image
than a glass ball. This version was optimized without errors of molding.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 550 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of -250 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 1.25.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.369367 | 2 | ACR | aperture stop, asphere |
| 2 | -1.065983 | 0.7462668 | air | asphere |
| 3 | infinity | 0.17 | 1.5168 / 64.17 | cover glass |

Materials: ACR is acrylic, index 1.4936. The cover glass is BK7 with its catalog index and Abbe
number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 6.2294099E-02 | -5.5291125E-02 | -3.1120665E+00 | 1.6599235E+01 | -4.0984209E+01 | 5.247658E+01 | -2.8392619E+01 |
| 2 | 0 | 3.103906E+00 | -5.3637556E+01 | 5.5748685E+02 | -3.3120561E+03 | 1.1226723E+04 | -2.0198113E+04 | 1.4960501E+04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.6667 | mm | 0.00667 | printed | Table 3 in text.md |
| na | sine of the edge ray at the specimen |  | 0.3518967 |  | 0.03 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the eye to the specimen. The object is the enlarged virtual image that the eye
  sees, 250 mm away on the side of the specimen, so its distance has a minus sign.
- Index: the patent only names acrylic (ACR). The index 1.4936 gives the printed focal length
  exactly.
- The cover glass of 0.17 mm is the last surface. The specimen lies at its back. The paraxial image
  is a little closer, the other rays meet at 0.170 to 0.171 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
