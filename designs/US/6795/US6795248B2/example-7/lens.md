# Optical disc lens or collimator, 4 elements, 1.7648 mm

- lens: US6795248B2/example-7
- source: US6795248B2
- example: Example 7 in text.md
- type: optical disc lens or collimator
- elements: 4
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.7648
- wavelength_um: 0.405
- reading: AI

## Description

An optical disc lens or collimator by Konica Minolta Opto, Inc. from the patent "Aberration
compensating optical element, optical system, optical pickup device, recorder and reproducer". It
has 4 elements and 5 aspheric surfaces. The focal length is 1.7648 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 405 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² in mm at the design wavelength of 0.405
  um, first order. At another wavelength λ the path is φ λ / 0.405 (λ in um). A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2.992. This is 2 x 1.76 x 0.85; the patent prints the numerical aperture
  0.85 on the disk side.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -27.62 | 1.5 | 1.52491 | element 1, asphere, diffractive |
| 2 | 28.168 | 5 | air | asphere, diffractive |
| 3 | 1.959 | 2.45 | 1.52469 | element 2, asphere |
| 4 | 10.207 | 0.05 | air | asphere |
| 5 | 0.892 | 1.1 | 1.52469 | element 3, asphere |
| 6 | infinity | 0.201 | air |  |
| 7 | infinity | 0.1 | 1.6195 | element 4 |
| 8 | infinity | 0.0001 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -5.4091 | -1.1312E-05 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 1.2966 | -4.2412E-07 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | -0.16847 | -4.8527E-03 | -3.6816E-04 | -3.6905E-04 | -2.1477E-04 | -6.5049E-05 | 1.33E-04 | -4.2576E-05 |
| 4 | 83.955 | 5.4087E-03 | -6.1028E-03 | -1.4958E-02 | 1.9993E-02 | -1.7848E-02 | 0 | 0 |
| 5 | -0.74973 | 1.235E-01 | 1.6589E-02 | 1.8042E-01 | -1.0532E-01 | 0 | 0 | 0 |

| surface | C2 |
|---|---|
| 1 | -0.0094562 |
| 2 | -0.0093632 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f36 | focal length of the objective lens | surfaces 3 to 6 | 1.76 | mm | 0.01 | printed | text of the examples in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last two surfaces are the transparent cover layer of the disk. Real rays over the full
  numerical aperture of 0.85 meet the axis within 0.0004 mm of the paraxial focus, 0.001 mm behind
  the rear face of the cover layer or closer.
- The text prints the column of A12 for two of the surfaces without saying which. On the first and
  second face of the objective lens the rays meet as told above; on the third face they miss by 0.1
  mm or more.
- The grooves cancel the color fault of the objective lens. The second diffraction order is used:
  the optical path is 2 x (b2 h^2 + b4 h^4 + ...), with b as printed. With this factor the
  compensating element has no power, as the text says.
- Index at 404, 405 and 406 nm: surface 1 1.52506, 1.52491, 1.52476; surface 3 1.52485, 1.52469,
  1.52454; surface 5 the same; surface 7 1.61990, 1.61950, 1.61909.
- US6865025B2 prints the same examples.
- The table was read by an AI from the text of the patent and traced before it was taken.
- **Corrected:** the calculated image distance was 0.09855557 here. The narrow beam on the axis meets at 0.0001;
  two separate calculations agree on this.
