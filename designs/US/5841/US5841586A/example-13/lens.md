# Microscope objective with two gradient-index lenses, 20x, NA 0.4

- lens: US5841586A/example-13
- source: US5841586A
- example: embodiment 13
- type: microscope objective
- elements: 2
- surfaces: sphere
- materials: gradient index, model glass
- configurations: 1
- object: infinity
- magnification: 20
- numerical_aperture: 0.4
- wavelength_um: 0.58756, 0.65627, 0.48613, 0.43584
- reading: AI

## Description

Two elements only, both with a gradient. An ordinary 20x objective of this quality needs about
eight. By Olympus, from the patent "Optical system", which uses lenses whose index changes with the
distance from the axis against color errors.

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
- Entrance pupil diameter 7.2.
- Fields, field angle in deg as (x, y): (0, 0), (0, 3.5).
- Wavelengths: 0.58756, 0.65627, 0.48613, 0.43584 um. The main one is 0.58756 um.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -17.2541 | 4.5512 | gradient 2 | stop, surface 5 in the patent |
| 2 | sphere | -38.5480 | 21.7533 | air | surface 4 in the patent |
| 3 | sphere | 21.7010 | 14.0168 | gradient 1 | surface 3 in the patent |
| 4 | sphere | 7.0050 | 2.9234 | air | surface 2 in the patent |
| 5 | sphere | infinity | 0.17 | 1.52100 / 56.02 | cover glass |
| 6 | sphere | infinity | 0 | air | cover glass |
| 7 | sphere | infinity |  |  | image, the specimen |

Materials are index / Abbe number. For `gradient` see the next table.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.58756 | 1.65000 | -4.8005e-3 | -3.4095e-6 |
| 1 | 0.65627 | 1.64512 | -4.7988e-3 | -3.4509e-6 |
| 1 | 0.48613 | 1.66138 | -4.8026e-3 | -3.4578e-6 |
| 1 | 0.43584 | 1.67083 | -4.8021e-3 | -3.5223e-6 |
| 2 | 0.58756 | 1.65000 | -1.6941e-3 | 7.0683e-6 |
| 2 | 0.65627 | 1.64512 | -1.6794e-3 | 7.1329e-6 |
| 2 | 0.48613 | 1.66138 | -1.7326e-3 | 7.2042e-6 |
| 2 | 0.43584 | 1.67083 | -1.7696e-3 | 7.3600e-6 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9 | mm | 0.036 | printed | from the printed magnification and the printed tube lens, see the notes |
| wd | paraxial focus from the last surface of the table |  | 0 | mm | 0.0037 | printed | working distance in the head of the table; the tolerance is one depth of focus |

## Printed but not compared

- Plots of the aberrations: see the PDF.
- The numbers 1/V1, v_eFC and so on behind the gradient tables, which rate the color correction. See
  [text.md](../text.md).

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The spots at the specimen are 0.00014 mm RMS on the axis and 0.0004 mm at 3.5 deg, much
  smaller than the wavelength. The table does not say where the specimen is. The text says that the
  light leaves the objective parallel. The tube lens printed in the text (radii 68.7540 to 40.6610)
  has a focal length of 179.99, and 180 / 20 is a focal length of 9, which the table does not print.
  With a cover glass of 0.17 mm like in embodiment 15, which prints it, the front focus lies at the
  working distance to 0.0002 mm, which shows the reading is right.
- The patent marks the plane r1, 2.9234 mm in front of the first lens on the side of the specimen,
  as the stop. Here the stop is placed at surface 1, on the side of the parallel light. That is our
  choice.
