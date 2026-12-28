# Microscope objective with a gradient-index lens, 2 elements, 4x, NA 0.11

- lens: US5841586A/example-15
- source: US5841586A
- example: embodiment 15
- type: microscope objective
- elements: 2
- surfaces: sphere
- materials: gradient index, model glass
- configurations: 1
- object: infinity
- magnification: 4
- numerical_aperture: 0.11
- wavelength_um: 0.58756, 0.65627, 0.48613, 0.43584
- reading: AI

## Description

Two elements and a cover glass. The one next to the object has a gradient. By Olympus, from the
patent "Optical system", which uses lenses whose index changes with the distance from the axis
against color errors.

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
- Entrance pupil diameter 9.711.
- Fields, field angle in deg as (x, y): (0, 0), (0, 3.57).
- Wavelengths: 0.58756, 0.65627, 0.48613, 0.43584 um. The main one is 0.58756 um.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 12.0698 | 7.2321 | 1.43875 / 94.97 | stop, surface 6 in the patent |
| 2 | sphere | 62.2104 | 5.3177 | air | surface 5 in the patent |
| 3 | sphere | -22.4861 | 6.7259 | gradient 1 | surface 4 in the patent |
| 4 | sphere | -132.5540 | 26.0000 | air | surface 3 in the patent |
| 5 | sphere | infinity | 0.1700 | 1.52100 / 56.02 | cover glass |
| 6 | sphere | infinity | 0 | air | cover glass |
| 7 | sphere | infinity |  |  | image, the specimen |

Materials are index / Abbe number. For `gradient` see the next table.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.58756 | 1.65000 | -9.6284e-4 | 1.1792e-5 | 5.7019e-9 |
| 1 | 0.65627 | 1.64512 | -9.6436e-4 | 1.1804e-5 | 5.7076e-9 |
| 1 | 0.48613 | 1.66138 | -9.5930e-4 | 1.1764e-5 | 5.6886e-9 |
| 1 | 0.43584 | 1.67083 | -9.5292e-4 | 1.1708e-5 | 5.6043e-9 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 45 | mm | 1.2 | printed | from the printed magnification and the printed tube lens, see the notes |
| wd | paraxial focus from the last surface of the table |  | 0 | mm | 0.06 | printed | working distance in the head of the table; the tolerance is one depth of focus |

## Printed but not compared

- Plots of the aberrations: see the PDF.
- The numbers 1/V1, v_eFC and so on behind the gradient tables, which rate the color correction. See
  [text.md](../text.md).

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The spots at the specimen are 0.004 mm RMS on the axis and 0.007 mm at the edge. The tube
  lens printed in the text (radii 68.7540 to 40.6610) has a focal length of 179.99, so magnification
  4 means a focal length of 45. It comes out as 44.14, which is a magnification of 4.08. The patent
  seems to round it to 4, so the tolerance of the focal length is wide. The focus is 0.06 mm from
  the specimen, within the depth of focus, and the picture is still sharp for NA 0.11.
- The patent marks no stop. It is placed at surface 1 here, and that is our choice.
