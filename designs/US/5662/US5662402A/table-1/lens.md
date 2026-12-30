# Projection lens for a flat computer display, 6 elements with a Fresnel lens, 255 mm

- lens: US5662402A/table-1
- source: US5662402A
- example: Table 1 and table 2
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 254.956
- wavelength_um: 0.5876
- reading: AI

## Description

A lens that projects the picture of a 10.4 inch liquid crystal display onto a large screen, by
Samsung Aerospace. A big acrylic Fresnel lens stands right in front of the display and bends its
light into a lens of normal size.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2020 from surface 1.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 79.5.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 129.6071 | 16 | 1.696802 / 55.4 | element 1 |
| 2 | -1345.7888 | 0.12 | air |  |
| 3 | infinity | 17.95 | air | stop |
| 4 | -125.8204 | 8 | 1.672701 / 32.2 | element 2 |
| 5 | 169.6892 | 12.96 | air |  |
| 6 | -3091.1859 | 18 | 1.7130 / 53.9 | element 3 |
| 7 | -101.512 | 0.1 | air |  |
| 8 | 97.217 | 14 | 1.7130 / 53.9 | element 4 |
| 9 | 90.6759 | 82.5 | air |  |
| 10 | -96.2033 | 8 | 1.491 / 61.3 | acrylic, asphere |
| 11 | -105.8315 | 123.67 | air |  |
| 12 | 332.2063 | 7 | 1.491 / 61.3 | Fresnel lens, asphere |
| 13 | infinity | 14.39314 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -0.5301059961 | -2.595813E-07 | 6.796243E-11 | -1.416262E-14 | 9.349121E-19 |
| 12 | -11773.469 | 5.022582E-07 | -3.281661E-11 | 8.55752E-16 | -7.441632E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 254.956 | mm | 0.4 | printed | description, "focal length of the total optical system" |
| f_fresnel | focal length of the Fresnel lens (surfaces 12 to 13) |  | 676.59 | mm | 0.5 | printed | description |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The Fresnel lens is given here as an ordinary lens with the aspheric surface of its grooves. The
  table prints it in the same way.
- Object distance: a picture of 1150 mm at a distance of 2020 mm from a display picture of about 159
  mm, as printed. That is 7.2 times; the calculation gives 7.4 times. The table prints 12.0 mm
  behind the last surface; the sharp picture lies at 14.4 mm for this distance and at 12.0 mm for a
  screen 2160 mm away.
- Field: the 159 mm of the text are read as the diagonal of the display picture.
- The focal length is printed "254,956 mm" with a comma.
- The table was read by an AI from the text of the patent and traced before it was taken.
