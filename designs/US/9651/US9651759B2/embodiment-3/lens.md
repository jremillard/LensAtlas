# Miniature camera lens, 6 elements, 3.27 mm, f/2.2

- lens: US9651759B2/embodiment-3
- source: US9651759B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.27
- f_number: 2.2
- half_field_deg: 41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing lens system,
image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 3.27 mm at f/2.2, with a half field of 41 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.013 | air | stop |
| 2 | 5.367 | 0.241 | 1.535 / 55.7 | element 1, asphere |
| 3 | 9.289 | 0.2 | air | asphere |
| 4 | 2.487 | 0.613 | 1.544 / 55.9 | element 2, asphere |
| 5 | -4.305 | 0.1 | air | asphere |
| 6 | -65.974 | 0.238 | 1.64 / 23.3 | element 3, asphere |
| 7 | 3.208 | 0.466 | air | asphere |
| 8 | -6.246 | 0.591 | 1.544 / 55.9 | element 4, asphere |
| 9 | -2.138 | 0.178 | air | asphere |
| 10 | -0.886 | 0.221 | 1.661 / 20.4 | element 5, asphere |
| 11 | -1.226 | 0.1 | air | asphere |
| 12 | 0.929 | 0.688 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.82 | 0.7 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.238 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -39.156 | -1.0152E-01 | -6.9371E-02 | 3.587E-02 | -5.716E-02 | -1.1958E-02 | 8.0427E-02 | 0 |
| 3 | -44.004 | -2.0754E-01 | -2.6092E-02 | 2.8442E-02 | 1.8083E-02 | 0 | 0 | 0 |
| 4 | -2.8493 | -5.0942E-02 | -9.1988E-02 | 1.1542E-01 | -5.6307E-02 | 0 | 0 | 0 |
| 5 | -17.073 | -9.2947E-02 | 1.0299E-01 | -1.0503E-01 | -2.7587E-02 | 6.5846E-02 | -2.6338E-02 | 0 |
| 6 | -90 | -1.3536E-01 | 1.886E-01 | 2.3396E-03 | -1.3493E-01 | 5.7198E-02 | -9.649E-04 | 0 |
| 7 | -20.944 | -8.7279E-03 | -1.3804E-02 | 1.5192E-01 | -1.8854E-01 | 1.0376E-01 | -2.6212E-02 | 0 |
| 8 | -55.426 | -8.0353E-02 | -7.5364E-03 | -3.5041E-02 | -8.7072E-03 | 1.0988E-02 | 6.8306E-02 | -3.9537E-02 |
| 9 | 1.2271 | -9.6037E-02 | -1.184E-02 | 2.3956E-02 | 3.0972E-02 | -6.6598E-03 | -2.3278E-03 | 0 |
| 10 | -6.6406 | -1.8626E-01 | -3.1936E-02 | 1.4529E-01 | -4.467E-02 | -1.1205E-02 | 2.8965E-03 | 6.0559E-04 |
| 11 | -0.54174 | 9.7935E-02 | -3.0281E-02 | 5.441E-03 | 8.2564E-03 | -1.5274E-03 | -2.047E-03 | 7.9607E-04 |
| 12 | -7.0183 | -1.1594E-01 | 4.9439E-02 | -3.9503E-02 | 2.1355E-02 | -5.9538E-03 | 8.397E-04 | -4.8857E-05 |
| 13 | -3.5762 | -6.7942E-02 | 2.6339E-02 | -9.2505E-03 | 2.2432E-03 | -3.5437E-04 | 3.2368E-05 | -1.2926E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.27 | mm | 0.0131 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 23.26 | mm | 0.186 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.99 | mm | 0.0239 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.78 | mm | 0.0382 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.68 | mm | 0.0454 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.52 | mm | 0.0522 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 10.47 | mm | 0.0838 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
