# Microscope objective with a gradient-index lens, 3 elements, 40x, NA 0.64

- lens: US5841586A/example-14
- source: US5841586A
- example: embodiment 14
- type: microscope objective
- elements: 3
- surfaces: sphere
- materials: gradient index, model glass
- configurations: 1
- object: infinity
- magnification: 40
- numerical_aperture: 0.64
- wavelength_um: 0.58756, 0.65627, 0.48613, 0.43584
- reading: AI

## Description

Three elements, the thick middle one with a gradient. By Olympus, from the patent "Optical system",
which uses lenses whose index changes with the distance from the axis against color errors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Index and Abbe number are at the d line (587.6 nm).
- Gradient index: n(r) = N0 + N1 r² + N2 r⁴ + N3 r⁶ in the material, where r is the distance from
  the axis in mm. The index does not change along z. The table of the gradients gives the numbers
  for four wavelengths.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 5.76.
- Fields, field angle in deg as (x, y): (0, 0), (0, 3.5).
- Wavelengths: 0.58756, 0.65627, 0.48613, 0.43584 um. The main one is 0.58756 um.
- Image: surface 9, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -6.2581 | 12.1630 | 1.88300 / 40.78 | stop, surface 6 in the patent |
| 2 | sphere | -12.8668 | 13.3407 | air | surface 5 in the patent |
| 3 | sphere | 14.6361 | 18.1895 | gradient 1 | surface 4 in the patent |
| 4 | sphere | 6.8320 | 0.0500 | air | surface 3 in the patent |
| 5 | sphere | 2.1531 | 2.4788 | 1.49700 / 81.61 | surface 2 in the patent |
| 6 | sphere | 3.2794 | 0.61 | air | surface 1 in the patent |
| 7 | sphere | infinity | 0.17 | 1.52100 / 56.02 | cover glass |
| 8 | sphere | infinity | 0 | air | cover glass |
| 9 | sphere | infinity |  |  | image, the specimen |

Materials are index / Abbe number. For `gradient` see the next table.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.58756 | 1.65000 | -1.7589e-3 | -2.7403e-6 | -5.6429e-9 |
| 1 | 0.65627 | 1.64512 | -1.7725e-3 | -2.7968e-6 | -5.7091e-9 |
| 1 | 0.48613 | 1.66138 | -1.7270e-3 | -2.6173e-6 | -5.4950e-9 |
| 1 | 0.43584 | 1.67083 | -1.7011e-3 | -2.5096e-6 | -4.6903e-9 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.018 | printed | from the printed magnification and the printed tube lens, see the notes |
| wd | paraxial focus from the last surface of the table |  | 0 | mm | 0.0014 | printed | working distance in the head of the table; the tolerance is one depth of focus |

## Printed but not compared

- Plots of the aberrations: see the PDF.
- The numbers 1/V1, v_eFC and so on behind the gradient tables, which rate the color correction. See
  [text.md](../text.md).

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The spots at the specimen are 0.0002 mm RMS on the axis and 0.0004 mm at 3.5 deg, much
  smaller than the wavelength. The text says that the light leaves the objective parallel. The tube
  lens printed in the text (radii 68.7540 to 40.6610) has a focal length of 179.99, and 180 / 40 is
  a focal length of 4.5, which the table does not print. The cover glass of 0.17 mm is not in the
  table either. It is taken from embodiment 15. With it the front focus lies at the working distance
  to 0.0001 mm.
- The patent marks no stop. It is placed at surface 1 here, and that is our choice.
