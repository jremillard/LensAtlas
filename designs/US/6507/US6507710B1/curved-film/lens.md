# Lens that prints the date on film in a camera, 5.14 mm, 1 to 1

- lens: US6507710B1/curved-film
- source: US6507710B1
- example: Tables 14 and 15 in text.md
- type: projection lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 5.14
- wavelength_um: 0.5876
- reading: AI

## Description

A single plastic lens by Fuji Photo Film for a one-time-use camera. It projects a tiny display with
the date onto the film, about 1 to 1. The front face is spherical, the rear face aspheric. This
version is for a film that is curved.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index and the Abbe number are those of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 9.15 from surface 1.
- Stop: 1.1 in front of surface 1.
- Aperture: 1.06 mm diameter at the stop.
- Field: not given in the text.
- Image plane: at the paraxial focus of the table, compared below with the printed distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15.438 | 1.2 | 1.492 / 57.5 | plastic |
| 2 | -2.2285 | 10.63723 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.328946 | 1.62E-02 | -2.03E-02 | 1.25E-02 | -2.76E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.14 | mm | 0.0206 | printed | text before the table in text.md |
| bf | paraxial image distance |  | 10.65 | mm | 0.02 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 0, the object, is a small liquid crystal display (long side 3.0 mm). The image is about
  the same size.
- Misprint corrected: the radius of surface 1 is -15.438, the patent text has -19.438. As printed
  the focal length is 5.00 mm and the image distance 10.07 mm; with -15.438 the printed 5.14 mm and
  (nearly) 10.65 mm come out.
- The table was read by an AI from the text of the patent and traced before it was taken.
