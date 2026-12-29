# Single-lens microscope lens 1.67 mm with two aspheres, NA 0.35, allows for shifted surfaces

- lens: US6847480B2/table-2
- source: US6847480B2
- example: Table 2, in text.md
- type: microscope objective
- elements: 1
- surfaces: sphere, even asphere
- materials: acrylic
- configurations: 1
- object: finite
- focal_length_mm: 1.666701
- wavelength_um: 0.55
- reading: AI

## Description

A tiny magnifying lens for a Leeuwenhoek microscope, that is a microscope with a single lens that is
held close to the eye, 150x. Molded in acrylic with two aspheric sides, it gives a far sharper image
than a glass ball. This version was optimized with the two sides shifted by 0.05 mm against each
other, a likely error of molding.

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
- Field: image heights up to 0.35.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.163953 | 2 | ACR | aperture stop, asphere |
| 2 | -1.212435 | 0.59991 | air | asphere |
| 3 | infinity | 0.17 | 1.5168 / 64.17 | cover glass |

Materials: ACR is acrylic, index 1.4936. The cover glass is BK7 with its catalog index and Abbe
number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -6.1514673E-02 | 3.2347474E-01 | -3.2038276E+00 | 1.4657368E+01 | -3.748167E+01 | 5.0917104E+01 | -2.8757526E+01 |
| 2 | 0 | 1.3423592E+00 | -2.0448887E+01 | 2.7687282E+02 | -2.1784114E+03 | 9.5817472E+03 | -2.1885386E+04 | 2.0228154E+04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.666701 | mm | 0.00667 | printed | Table 2 in text.md |
| magnification | magnification from the virtual image to the specimen |  | 0.006646647 |  | 2.66e-05 | printed | Table 2 in text.md |
| na | sine of the edge ray at the specimen |  | 0.3520356 |  | 0.03 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the lens data print a maximum field of 0.35 mm, as real image height, which is the height
  at the specimen.
- The table runs from the eye to the specimen. The object is the enlarged virtual image that the eye
  sees, 250 mm away on the side of the specimen, so its distance has a minus sign.
- Index: the patent only names acrylic (ACR). The index 1.4936 gives the printed focal length
  exactly.
- The cover glass of 0.17 mm is the last surface. The specimen lies at its back. The paraxial image
  is a little closer, the other rays meet at 0.170 to 0.171 mm.
- The patent has surface 2 shifted sideways by 0.05 mm (decenter X). Here the lens is centered.
- The table was read by an AI from the text of the patent and traced before it was taken.
